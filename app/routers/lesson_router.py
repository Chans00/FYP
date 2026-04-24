from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models.lesson_model import Lesson

router = APIRouter()

@router.get("/subject/{subject_id}")
def get_lessons_by_subject(
    subject_id: int,
    db: Annotated[Session, Depends(get_db)]):
    
    lessons = db.execute(
        select(Lesson).where(Lesson.subject_id == subject_id)
    ).scalars().all()
    
    if not lessons:
        raise HTTPException(status_code=404, detail="No lessons found for this subject")

    return lessons

@router.get("/{lesson_id}")
def get_lesson(
    lesson_id: int,
    db: Annotated[Session, Depends(get_db)]
):
    lesson = db.execute(
        select(Lesson).where(Lesson.lesson_id == lesson_id)
    ).scalar_one_or_none()

    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")

    return lesson
