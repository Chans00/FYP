from typing import Annotated
from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.database import get_db
from app.models.teacher_model import Teacher
from app.schemas.teacher_schema import TeacherCreate, TeacherResponse
from app.auth import create_access_token, hash_password, verify_password
from app.config import settings
from app.schemas.student_schema import Token

router = APIRouter(tags=["teachers"])

# -----------------------------
# REGISTER TEACHER
# -----------------------------
@router.post("/", response_model=TeacherResponse, status_code=status.HTTP_201_CREATED)
def create_teacher(
    teacher_data: TeacherCreate,
    db: Annotated[Session, Depends(get_db)]
):
    # Check email
    result = db.execute(
        select(Teacher).where(func.lower(Teacher.email) == teacher_data.email.lower())
    )
    existing_email = result.scalars().first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    new_teacher = Teacher(
        firstname=teacher_data.firstname,
        lastname=teacher_data.lastname,
        email=teacher_data.email.lower(),
        year_taught=teacher_data.year_taught,
        password=hash_password(teacher_data.password),
        subject_taught = teacher_data.subject_taught,
        role = teacher_data.role
    )

    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)

    return new_teacher


# -----------------------------
# LOGIN TEACHER
# -----------------------------
@router.post("/token", response_model=Token)
def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)],
):
    # OAuth2PasswordRequestForm sends username = email
    result = db.execute(
        select(Teacher).where(func.lower(Teacher.email) == form_data.username.lower())
    )
    teacher_obj = result.scalars().first()

    if not teacher_obj or not verify_password(form_data.password, teacher_obj.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": str(teacher_obj.teacher_id)},
        expires_delta=access_token_expires,
    )
    print(teacher_obj.email, " successfully logged in")

    return Token(access_token=access_token, token_type="bearer")
