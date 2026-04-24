from typing import Annotated
from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.database import get_db
from app.models.student_model import Student
from app.schemas.student_schema import StudentCreate, StudentResponse, Token
from app.auth import create_access_token, hash_password, verify_password
from app.config import settings

router = APIRouter(tags=["students"])

# -----------------------------
# REGISTER STUDENT
# -----------------------------
@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(
    student_data: StudentCreate,
    db: Annotated[Session, Depends(get_db)]
):
    # Check email
    result = db.execute(
        select(Student).where(func.lower(Student.email) == student_data.email.lower())
    )
    existing_email = result.scalars().first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    new_student = Student(
        firstname=student_data.firstname,
        lastname=student_data.lastname,
        email=student_data.email.lower(),
        year=student_data.year,
        password=hash_password(student_data.password),
        role = student_data.role
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# -----------------------------
# LOGIN STUDENT
# -----------------------------
@router.post("/token", response_model=Token)
def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)],
):
    # OAuth2PasswordRequestForm sends username = email
    result = db.execute(
        select(Student).where(func.lower(Student.email) == form_data.username.lower())
    )
    student_obj = result.scalars().first()

    if not student_obj or not verify_password(form_data.password, student_obj.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": str(student_obj.student_id)},
        expires_delta=access_token_expires,
    )
    print(student_obj.email, " successfully logged in")

    return Token(access_token=access_token, token_type="bearer")
