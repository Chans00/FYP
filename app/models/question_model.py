from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base

class Question(Base):
    __tablename__ = "question"

    question_id = Column(Integer, primary_key=True, index=True)
    question_number = Column(String(2), nullable=False)
    question = Column(Text, nullable=False)
    options = Column(Text, nullable=False)  # store JSON string or comma-separated options
    quiz_id = Column(Integer, ForeignKey("quizzes.quiz_id"), nullable=False)
    correct_answer= Column(Text, nullable=False)