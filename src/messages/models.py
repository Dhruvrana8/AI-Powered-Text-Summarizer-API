from pydantic import BaseModel
from datetime import datetime
from uuid import UUID


class MessageBase(BaseModel):
    sender: str  # can be "user" or "ai"
    content: str


class MessageCreate(MessageBase):
    pass


class MessageResponse(MessageBase):
    id: UUID
    chat_id: UUID
    created_at: datetime

    class Config:
        orm_mode = True  # Enables ORM objects to be returned directly from DB
