from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Workout(Base):
    __tablename__ = "workouts"

    id           = Column(Integer, primary_key=True, index=True)
    user_id      = Column(Integer, ForeignKey("users.id"), nullable=False)
    title        = Column(String)
    goal         = Column(String)
    level        = Column(String)
    equipment    = Column(String)
    duration     = Column(Integer)
    injuries     = Column(String)
    soreness     = Column(String)
    from_cache   = Column(Boolean, default=False)
    payload      = Column(Text)
    completed    = Column(Boolean, default=False)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    created_at   = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="workouts")
