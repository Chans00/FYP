from pydantic import BaseModel
from datetime import datetime

class SubmissionBase(BaseModel):
    quiz_id: int
    student_id: int
    score: float
    marked: bool = False

class SubmissionCreate(SubmissionBase):
    pass

class SubmissionResponse(SubmissionBase):
    submission_id: int
    submittted_at: datetime

    class Config:
        orm_mode = True
