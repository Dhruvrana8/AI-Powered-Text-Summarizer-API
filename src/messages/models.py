from pydantic import BaseModel
from datetime import datetime
from uuid import UUID


class MessageBase(BaseModel):
    sender: str  # can be "user" or "assistant"
    content: str
    chat_id: UUID


class MessageCreate(MessageBase):
    pass


class MessageResponse(BaseModel):
    id: UUID
    sender: str
    content: str
    chat_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True  # Enables ORM objects to be returned directly from DB
