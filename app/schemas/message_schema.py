from pydantic import BaseModel
from datetime import datetime

class MessageBase(BaseModel):
    content: str
    sender_id: int
    sender_role: str   # "student" or "teacher"
    receiver_id: int
    receiver_role: str # "student" or "teacher"

class MessageCreate(MessageBase):
    pass

class MessageResponse(MessageBase):
    message_id: int
    sent_at: datetime

    class Config:
        orm_mode = True

