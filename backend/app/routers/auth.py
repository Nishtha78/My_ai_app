from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import bcrypt
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserRegister, UserLogin, UserOut, UserUpdate, TokenOut
from app.auth.jwt import create_access_token, get_current_user

router = APIRouter()

def _hash(pw: str) -> str:
    return bcrypt.hashpw(pw.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def _verify(pw: str, hashed: str) -> bool:
    return bcrypt.checkpw(pw.encode("utf-8"), hashed.encode("utf-8"))

def _csv(lst): return ",".join(lst)
def _list(csv): return csv.split(",") if csv else ["None"]

def _to_out(u):
    return UserOut(
        id=u.id, name=u.name, email=u.email, level=u.level, goal=u.goal,
        equipment=_list(u.equipment), duration=u.duration,
        injuries=_list(u.injuries), soreness=_list(u.soreness),
        yoga_day=u.yoga_day, streak=u.streak,
    )

@router.post("/register", response_model=TokenOut, status_code=201)
async def register(body: UserRegister, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(select(User).where(User.email == body.email))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(
        name=body.name, email=body.email, hashed_pw=_hash(body.password),
        level=body.level, goal=body.goal, equipment=_csv(body.equipment),
        duration=body.duration, injuries=_csv(body.injuries),
        soreness=_csv(body.soreness), yoga_day=body.yoga_day,
    )
    db.add(user)
    await db.flush()
    token = create_access_token({"sub": str(user.id)})
    return TokenOut(access_token=token, user=_to_out(user))

@router.post("/login", response_model=TokenOut)
async def login(body: UserLogin, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == body.email))
    user = result.scalar_one_or_none()
    if not user or not _verify(body.password, user.hashed_pw):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": str(user.id)})
    return TokenOut(access_token=token, user=_to_out(user))

@router.get("/me", response_model=UserOut)
async def me(user: User = Depends(get_current_user)):
    return _to_out(user)

@router.patch("/me", response_model=UserOut)
async def update_me(body: UserUpdate, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    if body.name      is not None: user.name      = body.name
    if body.level     is not None: user.level     = body.level
    if body.goal      is not None: user.goal      = body.goal
    if body.equipment is not None: user.equipment = _csv(body.equipment)
    if body.duration  is not None: user.duration  = body.duration
    if body.injuries  is not None: user.injuries  = _csv(body.injuries)
    if body.soreness  is not None: user.soreness  = _csv(body.soreness)
    if body.yoga_day  is not None: user.yoga_day  = body.yoga_day
    db.add(user)
    return _to_out(user)
