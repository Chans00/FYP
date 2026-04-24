from pydantic import BaseModel, Field

class SubjectBase(BaseModel):
    name: str = Field(max_length=255)
    year: int
class SubjectCreate(SubjectBase):
    pass

class SubjectResponse(SubjectBase):  #whats being returned to the user + the primary key
    subject_id: int

    class Config:
        orm_mode = True
