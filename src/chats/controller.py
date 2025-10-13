from typing import List
from fastapi import APIRouter
from uuid import UUID
from ..database.core import DbSession
from . import models
from . import service
from ..auth.service import CurrentUser

router = APIRouter(
    prefix="/chats",
    tags=["Chats"]
)


@router.get("/", response_model=List[models.ChatResponse])
def get_all_chats(current_user: CurrentUser, db: DbSession):
    return service.get_all_chats(db, current_user.get_uuid())


@router.post("/", response_model=models.ChatResponse)
def create_chat(current_user: CurrentUser, db: DbSession):
    return service.create_chat(db, current_user.get_uuid())


@router.get("/{chat_id}", response_model=models.ChatResponse)
def get_chat(chat_id: UUID, current_user: CurrentUser, db: DbSession):
    return service.get_chat(db, chat_id, current_user.get_uuid())


@router.delete("/{chat_id}", response_model=models.ChatResponse)
def delete_chat(chat_id: UUID, current_user: CurrentUser, db: DbSession):
    return service.delete_chat(db, chat_id, current_user.get_uuid())
