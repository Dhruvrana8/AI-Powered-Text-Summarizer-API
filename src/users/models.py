from datetime import datetime

from pydantic import BaseModel, EmailStr
from uuid import UUID


class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    first_name: str
    last_name: str
    created_at: datetime


class PasswordChange(BaseModel):
    current_password: str
    new_password: str
    new_password_confirm: str
