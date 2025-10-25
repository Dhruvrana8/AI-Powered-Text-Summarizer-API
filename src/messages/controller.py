from fastapi import APIRouter, status, Depends
from uuid import UUID
from typing import List

from ..database.core import DbSession
from . import models
from . import service
from ..auth.service import CurrentUser

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)


@router.get("/{chat_id}", response_model=List[models.MessageResponse])
def get_messages(chat_id: UUID, db: DbSession):
    return service.get_messages(db, chat_id)


@router.post("/", response_model=dict)
def create_or_add_message(message: models.MessageCreate, db: DbSession):
    return service.create_or_add_message(db, message.chat_id, message)
