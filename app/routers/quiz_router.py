from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import select
import ast
from app.database import get_db
from app.models.quiz_model import Quiz
from app.models.subject_model import Subject
from app.models.question_model import Question
router = APIRouter()

@router.get("/subject/{subject_id}")
def get_quizzes_by_subject(
    subject_id: int,
    db: Annotated[Session, Depends(get_db)]):
    
    quizzes = db.execute(
        select(Quiz).where(Quiz.lesson_id == subject_id)
    ).scalars().all()
    
    if not quizzes:
        raise HTTPException(status_code=404, detail="No quizzes found for this subject")

    return quizzes

@router.get("/{quiz_id}")
def get_quiz(
    quiz_id: int,
    db: Annotated[Session, Depends(get_db)]
):
    quiz = db.execute(
        select(Quiz).where(Quiz.quiz_id == quiz_id)
    ).scalar_one_or_none()

    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    return quiz

@router.get("/{quiz_id}/questions")
def get_questions_for_quiz(
    quiz_id: int,
    db: Annotated[Session, Depends(get_db)]
):
    question = db.execute(
        select(Question).where(Question.quiz_id == quiz_id)
    ).scalars().all()

    if not question:
        raise HTTPException(status_code=404, detail="No questions found for this quiz")

     # Convert string to list
    for q in question:
        if isinstance(q.options, str):
            q.options = ast.literal_eval(q.options)
            
    return question
