import json
import redis.asyncio as aioredis
from app.config import settings

_redis = None

async def get_redis():
    global _redis
    if _redis is None:
        _redis = await aioredis.from_url(settings.REDIS_URL, decode_responses=True)
    return _redis

def build_cache_key(level, goal, equipment, duration, injuries, soreness):
    eq  = ",".join(sorted(equipment))
    inj = ",".join(sorted(injuries))
    sor = ",".join(sorted(soreness))
    return f"workout:{level}:{goal}:{eq}:{duration}:{inj}:{sor}"

async def cache_get(key):
    r = await get_redis()
    val = await r.get(key)
    return json.loads(val) if val else None

async def cache_set(key, data):
    r = await get_redis()
    await r.set(key, json.dumps(data))

async def cache_export_all():
    r = await get_redis()
    keys = await r.keys("workout:*")
    results = []
    for k in keys:
        val = await r.get(k)
        if val:
            results.append({"key": k, "workout": json.loads(val)})
    return results
