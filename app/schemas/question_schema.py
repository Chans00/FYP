from pydantic import BaseModel, Field

class QuestionBase(BaseModel):
    question_number: str = Field(max_length=2)
    question: str
    options: str
    quiz_id: int

class QuestionCreate(QuestionBase):
    pass

class QuestionResponse(QuestionBase):
    question_id: int

    class Config:
        orm_mode = True
