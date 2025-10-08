from fastapi import FastAPI
from src.api import register_routes
from src.logging import configure_logging, LogLevels
from src.database.core import Base, engine

configure_logging(LogLevels.info)

app = FastAPI()
Base.metadata.create_all(bind=engine)

register_routes(app)
