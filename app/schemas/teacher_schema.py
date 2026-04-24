from pydantic import BaseModel, Field

class TeacherBase(BaseModel):
    firstname: str = Field(max_length=255)
    lastname: str = Field(max_length=255)
    subject_taught: str = Field(max_length = 50)
    email: str = Field(max_length=255)
    year_taught: int 
    role: str = Field(max_length=8)
    
class TeacherCreate(TeacherBase):
    password: str = Field(max_length=255)

class TeacherResponse(TeacherBase):
    teacher_id: int

    class Config:
        orm_mode = True
