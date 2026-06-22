import httpx
from app.config import settings

YT_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"

FALLBACK = {
    "Weight Loss":    [{"title":"30-Min Fat Burn HIIT",   "url":"https://www.youtube.com/results?search_query=30+min+fat+burn+hiit"}],
    "Muscle Gain":    [{"title":"Dumbbell Hypertrophy",   "url":"https://www.youtube.com/results?search_query=dumbbell+muscle+building"}],
    "Endurance":      [{"title":"Cardio Endurance",       "url":"https://www.youtube.com/results?search_query=cardio+endurance+home"}],
    "Flexibility":    [{"title":"Full Body Stretch",      "url":"https://www.youtube.com/results?search_query=full+body+flexibility+stretch"}],
    "Pilates":        [{"title":"Beginner Pilates",       "url":"https://www.youtube.com/results?search_query=beginner+pilates+full+body"}],
    "Yoga":           [{"title":"Morning Yoga Flow",      "url":"https://www.youtube.com/results?search_query=morning+yoga+flow+beginner"}],
    "General Fitness":[{"title":"Full Body Home Workout", "url":"https://www.youtube.com/results?search_query=full+body+home+workout"}],
}

async def search_youtube(goal, level):
    if not settings.YOUTUBE_API_KEY:
        return FALLBACK.get(goal, FALLBACK["General Fitness"])
    async with httpx.AsyncClient() as client:
        try:
            r = await client.get(YT_SEARCH_URL, params={"part":"snippet","q":f"{level} {goal} home workout","type":"video","maxResults":2,"key":settings.YOUTUBE_API_KEY}, timeout=8)
            r.raise_for_status()
            return [{"title":i["snippet"]["title"],"url":f"https://www.youtube.com/watch?v={i['id']['videoId']}","thumbnail":i["snippet"]["thumbnails"]["medium"]["url"]} for i in r.json().get("items",[])]
        except Exception:
            return FALLBACK.get(goal, FALLBACK["General Fitness"])
