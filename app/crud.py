from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.score_model import Score
from app.schemas.score_schema import ScoreCreate


def create_score(db: Session, score: ScoreCreate):
    new_score = Score(
        student_id=score.student_id,
        quiz_id=score.quiz_id,
        score=score.score
    )
    db.add(new_score)
    db.commit()
    db.refresh(new_score)
    return new_score


def get_scores_by_student(db: Session, student_id: int):
    return db.query(Score).filter(Score.student_id == student_id).all()


def get_scores_by_quiz(db: Session, quiz_id: int):
    return db.query(Score).filter(Score.quiz_id == quiz_id).all()
