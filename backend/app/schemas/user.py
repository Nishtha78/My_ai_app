from pydantic import BaseModel, EmailStr
from typing import Optional

class UserRegister(BaseModel):
    name: Optional[str] = None
    email: EmailStr
    password: str
    level: str = "Beginner"
    goal: str = "General Fitness"
    equipment: list[str] = ["None"]
    duration: int = 30
    injuries: list[str] = ["None"]
    soreness: list[str] = ["None"]
    yoga_day: bool = False

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    name: Optional[str]
    email: str
    level: str
    goal: str
    equipment: list[str]
    duration: int
    injuries: list[str]
    soreness: list[str]
    yoga_day: bool
    streak: int

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    name: Optional[str] = None
    level: Optional[str] = None
    goal: Optional[str] = None
    equipment: Optional[list[str]] = None
    duration: Optional[int] = None
    injuries: Optional[list[str]] = None
    soreness: Optional[list[str]] = None
    yoga_day: Optional[bool] = None

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut
