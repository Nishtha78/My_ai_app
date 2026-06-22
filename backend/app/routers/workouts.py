import json
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.database import get_db
from app.models.user import User
from app.models.workout import Workout
from app.schemas.workout import WorkoutRequest, SwapRequest, CompleteRequest, StreakOut
from app.services.cache_service import get_or_generate
from app.services.ai_service import get_swap_options
from app.auth.jwt import get_current_user, check_milestone

router = APIRouter()

def _csv(lst): return ",".join(lst)

@router.post("/generate")
async def generate(body: WorkoutRequest, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    workout_data, from_cache = await get_or_generate(body)
    record = Workout(
        user_id=user.id, title=workout_data.get("title", body.goal),
        goal=body.goal, level=body.level, equipment=_csv(body.equipment),
        duration=body.duration, injuries=_csv(body.injuries),
        soreness=_csv(body.soreness), from_cache=from_cache,
        payload=json.dumps(workout_data),
    )
    db.add(record)
    await db.flush()
    return {"workout_id": record.id, "from_cache": from_cache, **workout_data}

@router.post("/complete", response_model=StreakOut)
async def complete(body: CompleteRequest, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Workout).where(Workout.id == body.workout_id, Workout.user_id == user.id))
    record = result.scalar_one_or_none()
    if not record:
        raise HTTPException(status_code=404, detail="Workout not found")
    if record.completed:
        raise HTTPException(status_code=400, detail="Already completed")
    record.completed    = True
    record.completed_at = datetime.now(timezone.utc)
    now  = datetime.now(timezone.utc)
    if user.last_workout is None:
        user.streak = 1
    else:
        last = user.last_workout.replace(tzinfo=timezone.utc)
        diff = (now.date() - last.date()).days
        user.streak = user.streak + 1 if diff == 1 else (user.streak if diff == 0 else 1)
    user.last_workout = now
    db.add(user); db.add(record)
    return StreakOut(streak=user.streak, milestone=check_milestone(user.streak))

@router.get("/history")
async def history(limit: int = 20, offset: int = 0, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Workout).where(Workout.user_id == user.id, Workout.completed == True).order_by(desc(Workout.completed_at)).limit(limit).offset(offset))
    rows = result.scalars().all()
    return [{"id":r.id,"title":r.title,"goal":r.goal,"level":r.level,"duration":r.duration,"from_cache":r.from_cache,"completed_at":r.completed_at.isoformat() if r.completed_at else None,**json.loads(r.payload)} for r in rows]

@router.get("/streak", response_model=StreakOut)
async def streak(user: User = Depends(get_current_user)):
    return StreakOut(streak=user.streak, milestone=check_milestone(user.streak))

@router.post("/swap")
async def swap(body: SwapRequest, user: User = Depends(get_current_user)):
    return await get_swap_options(body)
