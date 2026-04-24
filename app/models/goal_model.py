from sqlalchemy import Column, Integer, String, Text, DateTime, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

class Goal(Base):
    __tablename__ = "goals"

    goal_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    user_id = Column(Integer, ForeignKey("student.student_id"), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    target_date = Column(Date, nullable=True)

    # Optional relationship
    user = relationship("Student")
