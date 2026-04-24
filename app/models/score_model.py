from sqlalchemy import Column, Integer, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Score(Base):
    __tablename__ = "score"

    score_id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("student.student_id"), nullable=False)
    quiz_id = Column(Integer, ForeignKey("quiz.quiz_id"), nullable=False)
    score = Column(Integer, nullable=False)
    