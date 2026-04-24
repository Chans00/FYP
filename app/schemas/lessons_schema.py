from pydantic import BaseModel, Field

class LessonBase(BaseModel):
    title: str = Field(max_length=100)
    content: str
    subject_id: int

class LessonCreate(LessonBase):
    pass

class LessonResponse(LessonBase):
    lesson_id: int

    class Config:
        orm_mode = True
