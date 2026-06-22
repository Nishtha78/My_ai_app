from app.redis_client import build_cache_key, cache_get, cache_set
from app.services.ai_service import generate_workout
from app.schemas.workout import WorkoutRequest

async def get_or_generate(req: WorkoutRequest):
    key = build_cache_key(req.level, req.goal, req.equipment, req.duration, req.injuries, req.soreness)
    cached = await cache_get(key)
    if cached:
        return cached, True
    workout = await generate_workout(req)
    await cache_set(key, workout)
    return workout, False
