from sqlalchemy import Column, String, DateTime, ForeignKey, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from ..database.core import Base


class Chat(Base):
    __tablename__ = "chat"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow(), nullable=False)
    summary = Column(String, nullable=True)
    is_deleted  = Column(Boolean, nullable=False, default=False)

    # Relationship to messages
    messages = relationship("Message", back_populates="chat", cascade="all, delete-orphan")
    user = relationship("User", backref="chats")

    def __repr__(self):
        return f"<Chat(title='{self.title}', created_at='{self.created_at}', summary='{self.summary}')>"
