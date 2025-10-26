from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from uuid import UUID
from ..messages.models import MessageResponse  # to include messages under chat


class ChatBase(BaseModel):
    title: Optional[str] = None
    summary: Optional[str] = None


class ChatCreate(ChatBase):
    title: Optional[str] = None


class ChatResponse(ChatBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    messages: Optional[List[MessageResponse]] = []  # Nested messages in chat

    class Config:
        from_attributes = True
