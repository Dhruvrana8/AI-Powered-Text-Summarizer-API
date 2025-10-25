from sqlalchemy.orm import Session
from . import models
from src.exceptions import ChatNotFoundError, InvalidSenderError
import logging
from uuid import UUID, uuid4
from src.entities.chats import Chat
from src.entities.message import Message, SenderType


def get_messages(db: Session, chat_id: UUID):
    chat = db.query(Chat).filter(Chat.id == chat_id,
                                 Chat.is_deleted == False).first()
    if not chat:
        logging.warning("Chat not found")
        raise ChatNotFoundError

    return db.query(Message).filter(Message.chat_id == chat.id).all()


def create_or_add_message(db: Session, chat_id: UUID, message: models.MessageBase):
    chat = db.query(Chat).filter(Chat.id == chat_id,
                                 Chat.is_deleted == False).first()
    if not chat:
        logging.warning("Chat not found")
        raise ChatNotFoundError

    # Just need to check if the user had send the sender type in some different format
    if not message.sender.islower():
        message.sender = message.sender.lower()
    print("The sender of the message is {}".format(message.sender), SenderType.user.value)
    print(message.sender != SenderType.user.value, message.sender != SenderType.assistant.value)

    # In Case the sender_type is not from the SenderType we need to raise the error
    if message.sender != SenderType.user.value and message.sender != SenderType.assistant.value:
        logging.warning("Message sender type is not user or assistant")
        raise InvalidSenderError

    # Convert Pydantic model to SQLAlchemy model
    sender_type = SenderType.user if message.sender == "user" else SenderType.assistant
    db_message = Message(
        id=uuid4(),
        chat_id=message.chat_id,
        sender=sender_type,
        content=message.content
    )

    db.add(db_message)
    db.commit()
    db.refresh(db_message)

    return {
        "status": "success",
        "message_id": db_message.id
    }
