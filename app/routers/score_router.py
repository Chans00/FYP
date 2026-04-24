from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.score_schema import ScoreCreate, ScoreResponse
from app.crud import create_score, get_scores_by_student, get_scores_by_quiz

router = APIRouter(prefix="/scores", tags=["Scores"])


@router.post("/", response_model=ScoreResponse)
def save_score(score: ScoreCreate, db: Session = Depends(get_db)):
    return create_score(db, score)


@router.get("/student/{student_id}", response_model=list[ScoreResponse])
def fetch_student_scores(student_id: int, db: Session = Depends(get_db)):
    return get_scores_by_student(db, student_id)


@router.get("/quiz/{quiz_id}", response_model=list[ScoreResponse])
def fetch_quiz_scores(quiz_id: int, db: Session = Depends(get_db)):
    return get_scores_by_quiz(db, quiz_id)
