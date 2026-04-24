from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models.subject_model import Subject

router = APIRouter()

@router.get("/by-year/{year}")
def get_subjects_by_year(year: int, db: Session = Depends(get_db)):
    subject = db.execute(
        select(Subject).where(Subject.year == year)
    ).scalars().all()

    return subject

