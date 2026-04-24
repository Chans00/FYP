from pydantic import BaseModel

class ScoreBase(BaseModel):
    student_id: int
    quiz_id: int
    score: int

class ScoreCreate(ScoreBase):
    pass

class ScoreResponse(ScoreBase):
    score_id: int
   
    class Config:
        orm_mode = True
