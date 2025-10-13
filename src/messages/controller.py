from fastapi import APIRouter, status
from uuid import UUID

from ..database.core import DbSession
from . import models
from . import service
from ..auth.service import CurrentUser

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)

