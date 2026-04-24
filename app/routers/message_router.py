from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import Annotated, List

"""
router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)

# SEND MESSAGE
@router.post("/", response_model=schemas.MessageResponse, status_code=status.HTTP_201_CREATED)
def create_message(
    message: schemas.MessageCreate,
    db: Annotated[Session, Depends(get_db)]
):
    new_message = models.Message(
        content=message.content,
        sender_id=message.sender_id,
        sender_role=message.sender_role,
        receiver_id=message.receiver_id,
        receiver_role=message.receiver_role
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    return new_message


# GET INBOX
@router.get("/inbox/{user_id}", response_model=List[schemas.MessageResponse])
def get_inbox(user_id: int, db: Session = Depends(get_db)):
    msgs = (
        db.query(models.Message)
        .filter(models.Message.receiver_id == user_id)
        .all()
    )
    return msgs


# GET SINGLE MESSAGE
@router.get("/{message_id}", response_model=schemas.MessageResponse)
def get_message(message_id: int, db: Session = Depends(get_db)):
    msg = (
        db.query(models.Message)
        .filter(models.Message.message_id == message_id)
        .first()
    )

    if not msg:
        raise HTTPException(status_code=404, detail="Message not found")

    return msg
"""