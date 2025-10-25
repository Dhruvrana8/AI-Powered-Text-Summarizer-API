from sqlalchemy.orm import Session
from . import models
from src.entities.user import User
from src.exceptions import UserNotFoundError, ChatNotFoundError
from ..users.models import UserResponse
import logging
from typing import List
from uuid import UUID, uuid4
from src.entities.chats import Chat


def get_all_chats(db: Session, user_id: UUID) -> List[models.ChatResponse]:
    return (
        db.query(Chat)
        .filter(Chat.user_id == user_id, Chat.is_deleted == False)
        .all()
    )


def create_chat(db: Session, user_id: UUID) -> models.ChatResponse:
    new_chat = Chat(id=uuid4(), user_id=user_id, title="New Chat")
    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)
    return new_chat


def get_chat(db: Session, chat_id: UUID, user_id: UUID) -> models.ChatResponse:
    chat = db.query(Chat).filter(Chat.id == chat_id,
                                 Chat.user_id == user_id, Chat.is_deleted == False).first()
    if not chat:
        logging.warning(f"Chat not found with ID: {chat_id}")
        raise ChatNotFoundError(chat_id)
    return chat


def delete_chat(db: Session, chat_id: UUID, user_id: UUID) -> models.ChatResponse:
    chat = db.query(Chat).filter(Chat.id == chat_id,
                                 Chat.user_id == user_id, Chat.is_deleted == False).first()
    if not chat:
        logging.warning(f"Chat not found with ID: {chat_id}")
        raise ChatNotFoundError(chat_id)
    chat.is_deleted = True
    db.commit()
    return chat
