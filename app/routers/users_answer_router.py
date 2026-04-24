#users_answer_router 
from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models.users_answer_model import UsersAnswer

@POST("/UsersAnswerSaved", response_model=Users_answerResponse, status_code=status.HTTP_201_CREATED,) )

def usersAnswerSaved(

)

usersAnswer = {models.UsersAnswer
    users_answer_id = users
    question_number =
    question =
    users_choice =
    quiz_id =
    question_id =
   } 
    db.add(usersAnswer)
    db.commit()
    db.refresh(usersAnswer)
    
    return usersAnswer