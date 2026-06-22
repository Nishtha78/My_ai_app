import json
import anthropic
from app.config import settings
from app.schemas.workout import WorkoutRequest, SwapRequest

_client = anthropic.AsyncAnthropic(api_key=settings.ANTHROPIC_API_KEY)

def _time_budget(duration, is_yoga):
    warmup_min   = max(round(duration * 0.10), 3)
    cooldown_min = max(round(duration * 0.10), 3)
    main_min     = duration - warmup_min - cooldown_min
    ex_count     = round(main_min / 4) if is_yoga else min(max(round(main_min / 4), 5), 10)
    stretch_cnt  = min(round(duration / 10) + 2, 6)
    return {"main_min": main_min, "ex_count": ex_count, "stretch_count": stretch_cnt}

def _build_prompt(req):
    inj = [x for x in req.injuries  if x != "None"]
    sor = [x for x in req.soreness  if x != "None"]
    inj_note = f"Avoid stress on: {', '.join(inj)}." if inj else ""
    sor_note = f"Go lighter on: {', '.join(sor)}." if sor else ""
    is_yoga    = req.goal == "Yoga"
    is_pilates = req.goal == "Pilates"
    tb = _time_budget(req.duration, is_yoga)

    if is_yoga:
        return f"""Create a personalized {req.duration}-minute yoga flow for a {req.level}. {inj_note} {sor_note}
Include {tb['ex_count']} yoga poses, {tb['stretch_count']} warm-up moves and {tb['stretch_count']} cool-down moves.
Return ONLY valid JSON: {{"title":"...","yogaIntro":"2-sentence intro","exercises":[{{"name":"...","icon":"...","hold":"...","instruction":"...","benefit":"..."}}],"warmup":[{{"name":"...","duration":"...","tip":"...","icon":"..."}}],"cooldown":[{{"name":"...","duration":"...","tip":"...","icon":"..."}}]}}"""

    pilates_note = "Include pilates moves: The Hundred, Roll-Up, Single Leg Circles, Swan, Teaser." if is_pilates else "Mix in 1-2 pilates core moves."
    return f"""Generate a {req.duration}-minute {req.goal} workout for a {req.level} using: {', '.join(req.equipment)}. {inj_note} {sor_note} {pilates_note}
Include exactly {tb['ex_count']} exercises timed to fill ~{tb['main_min']} minutes.
Include {tb['stretch_count']} warm-up and {tb['stretch_count']} cool-down stretches. Max 2 sets per stretch.
Return ONLY valid JSON: {{"title":"...","exercises":[{{"name":"...","sets":"...","reps":"...","rest":"...","tip":"...","icon":"...","durationMin":1}}],"warmup":[{{"name":"...","duration":"...","tip":"...","icon":"..."}}],"cooldown":[{{"name":"...","duration":"...","tip":"...","icon":"..."}}]}}"""

async def generate_workout(req):
    msg = await _client.messages.create(
        model="claude-sonnet-4-20250514", max_tokens=1500,
        messages=[{"role": "user", "content": _build_prompt(req)}],
    )
    text = "".join(b.text for b in msg.content if hasattr(b, "text"))
    return json.loads(text.replace("```json","").replace("```","").strip())

async def get_swap_options(req):
    inj = [x for x in req.injuries if x != "None"]
    sor = [x for x in req.soreness if x != "None"]
    prompt = f"""Give exactly 3 alternatives to replace "{req.exercise_name}" for a {req.level} doing {req.goal}, equipment: {', '.join(req.equipment)}.
{"Avoid: " + ', '.join(inj) + "." if inj else ""} {"Lighter on: " + ', '.join(sor) + "." if sor else ""}
Return ONLY a valid JSON array: [{{"name":"...","sets":"...","reps":"...","rest":"...","tip":"...","icon":"..."}}]"""
    msg = await _client.messages.create(
        model="claude-sonnet-4-20250514", max_tokens=600,
        messages=[{"role": "user", "content": prompt}],
    )
    text = "".join(b.text for b in msg.content if hasattr(b, "text"))
    return json.loads(text.replace("```json","").replace("```","").strip())
