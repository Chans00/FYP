from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base

class UsersAnswer(Base):
    __tablename__ = "users_answers"

    users_answer_id = Column(Integer, primary_key=True, index=True)
    question_number = Column(String(2), nullable=False)
    question = Column(Text, nullable=False)
    users_choice = Column(String, nullable=False)

    quiz_id = Column(Integer, ForeignKey("quizzes.quiz_id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.question_id"), nullable=False)
    
    # Optional relationships
    quiz = relationship("Quiz", back_populates="users_answers")
    question_ref = relationship("Question", back_populates="users_answers")          