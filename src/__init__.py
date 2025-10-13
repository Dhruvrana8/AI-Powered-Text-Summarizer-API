# Ensure ORM models are imported when the src package is imported so that
# SQLAlchemy can configure all mappers before metadata operations.
from .entities.user import User
from .entities.chats import Chat
from .entities.message import Message
