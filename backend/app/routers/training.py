import json
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from app.redis_client import get_redis
from app.auth.jwt import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/stats")
async def stats(_: User = Depends(get_current_user)):
    r = await get_redis()
    keys = await r.keys("workout:*")
    goals, levels, durations = {}, {}, []
    for key in keys:
        parts = key.removeprefix("workout:").split(":")
        if len(parts) >= 4:
            g, l, d = parts[1], parts[0], int(parts[3]) if parts[3].isdigit() else 0
            goals[g]  = goals.get(g, 0) + 1
            levels[l] = levels.get(l, 0) + 1
            durations.append(d)
    total = len(keys)
    return {"total_cached_workouts":total,"by_goal":goals,"by_level":levels,"average_duration_min":round(sum(durations)/len(durations),1) if durations else 0,"ready_for_fine_tune":total>=1000}

@router.get("/export/fine-tune")
async def export_fine_tune(_: User = Depends(get_current_user)):
    async def gen():
        r = await get_redis()
        keys = await r.keys("workout:*")
        for key in keys:
            raw = await r.get(key)
            if not raw: continue
            try:
                workout = json.loads(raw)
                parts   = key.removeprefix("workout:").split(":")
                meta    = {"level":parts[0],"goal":parts[1],"equipment":parts[2].split(","),"duration":int(parts[3]) if len(parts)>3 and parts[3].isdigit() else 30}
                prompt  = f"Generate a {meta['duration']}-minute {meta['goal']} workout for a {meta['level']} using: {', '.join(meta['equipment'])}."
                pair    = {"messages":[{"role":"user","content":prompt},{"role":"assistant","content":json.dumps(workout)}]}
                yield json.dumps(pair) + "\n"
            except: continue
    return StreamingResponse(gen(), media_type="application/x-ndjson", headers={"Content-Disposition":"attachment; filename=fitai_finetune.jsonl"})
