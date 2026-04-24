from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base

class Lesson(Base):
    __tablename__ = "lesson"

    lesson_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    content = Column(Text, nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.subject_id"), nullable=False)
