from pydantic import BaseModel
from datetime import datetime


class MessageBase(BaseModel):
    sender: str  # can be "user" or "ai"
    content: str


class MessageCreate(MessageBase):
    pass


class MessageResponse(MessageBase):
    id: int
    chat_id: int
    created_at: datetime

    class Config:
        orm_mode = True  # Enables ORM objects to be returned directly from DB
