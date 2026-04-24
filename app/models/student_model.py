from sqlalchemy import Column, Integer, String
from app.database import Base

class Student(Base):
    __tablename__ = "student"

    student_id = Column(Integer, primary_key=True, index=True)
    firstname = Column(String(255), nullable=False)
    lastname = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    year = Column(Integer, nullable=False)  # only for students
    role = Column(String(8), nullable=False) #student can either be a student or teacher