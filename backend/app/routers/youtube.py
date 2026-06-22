from fastapi import APIRouter, Depends
from app.services.youtube_service import search_youtube
from app.auth.jwt import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/search")
async def yt_search(goal: str, level: str = "Beginner", _: User = Depends(get_current_user)):
    return await search_youtube(goal, level)
