from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id              = Column(Integer, primary_key=True, index=True)
    name            = Column(String, nullable=True)
    email           = Column(String, unique=True, index=True, nullable=False)
    hashed_pw       = Column(String, nullable=False)
    level           = Column(String, default="Beginner")
    goal            = Column(String, default="General Fitness")
    equipment       = Column(String, default="None")
    duration        = Column(Integer, default=30)
    injuries        = Column(String, default="None")
    soreness        = Column(String, default="None")
    yoga_day        = Column(Boolean, default=False)
    streak          = Column(Integer, default=0)
    last_workout    = Column(DateTime(timezone=True), nullable=True)
    created_at      = Column(DateTime(timezone=True), server_default=func.now())
    theme           = Column(String, default="Metallic Studio")
    milestones_seen = Column(String, default="")

    workouts = relationship("Workout", back_populates="user", lazy="selectin")
