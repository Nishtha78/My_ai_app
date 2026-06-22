from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime

class WorkoutRequest(BaseModel):
    level: str
    goal: str
    equipment: list[str] = ["None"]
    duration: int = 30
    injuries: list[str] = ["None"]
    soreness: list[str] = ["None"]

class SwapRequest(BaseModel):
    exercise_name: str
    level: str
    goal: str
    equipment: list[str] = ["None"]
    injuries: list[str] = ["None"]
    soreness: list[str] = ["None"]

class WorkoutOut(BaseModel):
    id: int
    title: str
    goal: str
    level: str
    duration: int
    from_cache: bool
    payload: Any
    completed: bool
    created_at: datetime

    class Config:
        from_attributes = True

class CompleteRequest(BaseModel):
    workout_id: int

class StreakOut(BaseModel):
    streak: int
    milestone: Optional[int] = None
