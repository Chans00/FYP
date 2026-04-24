from fastapi.middleware.cors import CORSMiddleware   #this how you connect the vite -> fastAPI
from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.routers import student_router
from app.routers import teacher_router
from app.routers import LoginToken
from app.routers import subject_router
from app.routers import lesson_router
from app.routers import quiz_router
from app.routers import score_router
from app.crud import  create_score, get_scores_by_student, get_scores_by_quiz
from app.routers import goal_router

app = FastAPI()
   
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:5176",
    "http://127.0.0.1:5176",
]  #can this be anything

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(student_router.router, prefix="/students", tags=["students"])
app.include_router(teacher_router.router, prefix="/teachers", tags=["teachers"])
app.include_router(LoginToken.router, prefix="/users", tags=["users"])
app.include_router(subject_router.router, prefix="/subjects", tags=["subjects"])
app.include_router(lesson_router.router, prefix="/lessons", tags=["lessons"])
app.include_router(quiz_router.router, prefix="/quizzes", tags=["quizzes"])
app.include_router(score_router.router, prefix="/scores", tags=["Scores"])
app.include_router(goal_router.router)
#@app.on_event("startup")
#def startup(): 
#    Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "FastAPI is running!"}
 

