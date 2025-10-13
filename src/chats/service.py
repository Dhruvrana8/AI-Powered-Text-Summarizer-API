from sqlalchemy.orm import Session
from . import models
from src.entities.user import User
from src.exceptions import UserNotFoundError, ChatNotFoundError
from ..users.models import UserResponse
import logging
from typing import List
from uuid import UUID, uuid4
from src.entities.chats import Chat


def check_for_user(db: Session, user_id: UUID) -> UserResponse:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        logging.warning(f"User not found with ID: {user_id}")
        raise UserNotFoundError(user_id)
    return user


def get_all_chats(db: Session, user_id: UUID) -> List[models.ChatResponse]:
    check_for_user(db, user_id)
    chats = db.query(Chat).filter(Chat.user_id == user_id,
                                  Chat.is_deleted == False).all()
    return chats


def create_chat(db: Session, user_id: UUID) -> models.ChatResponse:
    check_for_user(db, user_id)
    new_chat = Chat(id=uuid4(), user_id=user_id, title="New Chat")
    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)
    return new_chat


def get_chat(db: Session, chat_id: UUID, user_id: UUID) -> models.ChatResponse:
    check_for_user(db, user_id)
    chat = db.query(Chat).filter(Chat.id == chat_id,
                                 Chat.user_id == user_id, Chat.is_deleted == False).first()
    if not chat:
        logging.warning(f"Chat not found with ID: {chat_id}")
        raise ChatNotFoundError(chat_id)
    return chat


def delete_chat(db: Session, chat_id: UUID, user_id: UUID) -> models.ChatResponse:
    check_for_user(db, user_id)
    chat = db.query(Chat).filter(Chat.id == chat_id,
                                 Chat.user_id == user_id, Chat.is_deleted == False).first()
    if not chat:
        logging.warning(f"Chat not found with ID: {chat_id}")
        raise ChatNotFoundError(chat_id)
    chat.is_deleted = True
    db.commit()
    return chat
