from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Message(Base):
    __tablename__ = "messages"

    message_id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    sent_at = Column(DateTime, default=datetime.utcnow)

    sender_id = Column(Integer, nullable=False)
    sender_role = Column(String(50), nullable=False)  # "student" or "teacher"

    receiver_id = Column(Integer, nullable=False)
    receiver_role = Column(String(50), nullable=False)  # "student" or "teacher"
