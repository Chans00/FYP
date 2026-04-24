from pydantic import BaseModel, Field


class StudentBase(BaseModel):
    firstname: str = Field(max_length=255)
    lastname: str = Field(max_length=255)
    year: int
    email: str = Field(max_length=255)

class StudentCreate(StudentBase):
    password: str = Field(max_length=255)

class StudentResponse(StudentBase):
    student_id: int
    
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str
        
    class Config:
        orm_mode = True
