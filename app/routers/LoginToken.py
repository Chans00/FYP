from typing import Annotated
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.database import get_db
from app.models.student_model import Student
from app.models.teacher_model import Teacher
from app.schemas.student_schema import Token
from app.auth import create_access_token, verify_password
from app.config import settings

router = APIRouter(tags=["users"])

@router.post("/token")
def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)],
):
    email = form_data.username.lower()
    password = form_data.password

    # -----------------------------
    # 1. TRY STUDENT LOGIN
    # -----------------------------
    student_result = db.execute(
        select(Student).where(func.lower(Student.email) == email)
    )
    student_obj = student_result.scalars().first()

    if student_obj and verify_password(password, student_obj.password):
        access_token = create_access_token(
            data={"sub": str(student_obj.student_id), "role": "student"},
            expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "role": "student",
            "student_id": student_obj.student_id,
            "year": student_obj.year,          # ⭐ THIS FIXES YOUR SUBJECTS PAGE
            "firstname": student_obj.firstname
        }

    # -----------------------------
    # 2. TRY TEACHER LOGIN
    # -----------------------------
    teacher_result = db.execute(
        select(Teacher).where(func.lower(Teacher.email) == email)
    )
    teacher_obj = teacher_result.scalars().first()

    if teacher_obj and verify_password(password, teacher_obj.password):
        access_token = create_access_token(
            data={"sub": str(teacher_obj.teacher_id), "role": "teacher"},
            expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "role": "teacher",
            "teacher_id": teacher_obj.teacher_id,
            "firstname": teacher_obj.firstname
        }

    # -----------------------------
    # 3. IF BOTH FAIL
    # -----------------------------
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Incorrect email or password",
        headers={"WWW-Authenticate": "Bearer"},
    )
