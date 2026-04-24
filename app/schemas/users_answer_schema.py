from pydantic import BaseModel, Field

class UserAnswerBase(BaseModel):
    question_number: str = Field(max_length=2)
    question: str
    users_choice: str
    quiz_id: int
    question_id: int

class UserAnswerCreate(UserAnswerBase):
    pass

class UserAnswerResponse(UserAnswerBase):
    users_answer_id: int

    class Config:
        orm_mode = True
