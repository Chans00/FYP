from pydantic import BaseModel, Field

class StudentBase(BaseModel):
    firstname: str = Field(max_length=255)
    lastname: str = Field(max_length=255)
    year: int
    email: str = Field(max_length=255)
    role: str = Field(max_length=8)
    
class StudentCreate(StudentBase):
    password: str

class StudentResponse(StudentBase):
    student_id: int

class Token(BaseModel):
    access_token: str
    token_type: str
    
class Config:
    orm_mode = True
