from pydantic import BaseModel
from datetime import datetime, date

class GoalBase(BaseModel):
    title: str 
    description: str | None = None
    user_id: int
    target_date: date | None = None

class GoalCreate(GoalBase):
    pass

class GoalResponse(GoalBase):
    goal_id: int
    created_at: datetime

    class Config:
        orm_mode = True
