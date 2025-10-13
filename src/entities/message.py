from sqlalchemy import Column, String, DateTime, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
import enum
from ..database.core import Base


class SenderType(enum.Enum):
    user = "user"
    assistant = "assistant"


class Message(Base):
    __tablename__ = "message"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    chat_id = Column(UUID(as_uuid=True), ForeignKey("chat.id"), nullable=False)
    sender = Column(Enum(SenderType), nullable=False)
    content = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow(), nullable=False)

    # Relationship to chat
    chat = relationship("Chat", back_populates="messages")

    def __repr__(self):
        return f"<Message(sender='{self.sender.value}', created_at='{self.created_at}')>"
