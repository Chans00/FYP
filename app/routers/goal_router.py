from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Annotated
from sqlalchemy import select
from app.database import get_db
from app.models.goal_model import Goal
from app.schemas.goal_schema import GoalCreate, GoalResponse

router = APIRouter()

@router.post("/createGoal", response_model=GoalResponse, status_code=status.HTTP_201_CREATED)
def create_goal(
    goal_data: GoalCreate,
    db: Annotated[Session, Depends(get_db)]
):
    new_goal = Goal(
        title=goal_data.title,
        description=goal_data.description,
        user_id=goal_data.user_id,
        target_date=goal_data.target_date
    )

    db.add(new_goal)
    db.commit()
    db.refresh(new_goal)

    return new_goal


@router.get("/Goals/{user_id}")
def get_goals(user_id: int, db: Session = Depends(get_db)):
    goal = db.execute(
        select(Goal).where(Goal.user_id == user_id)
    ).scalars().all()

    return goal
    

@router.get("/Goal/{goal_id}")
def get_goal(goal_id: int, db: Session = Depends(get_db)):
    goal = db.execute(
        select(Goal).where(Goal.goal_id == goal_id)
    ).scalars().all()

    return goal