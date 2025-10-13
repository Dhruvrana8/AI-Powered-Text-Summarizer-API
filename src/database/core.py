from typing import Annotated
from fastapi import Depends
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from sqlalchemy.exc import SQLAlchemyError
import os
from dotenv import load_dotenv

load_dotenv()

""" You can add a DATABASE_URL environment variable to your .env file """
DATABASE_URL = os.getenv("DATABASE_URL")

""" Provide a safe SQLite fallback for local development """
if not DATABASE_URL or DATABASE_URL.strip() == "":
    DATABASE_URL = "sqlite:///./app.db"

# For SQLite, check_same_thread=False is often required in FastAPI
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith(
    "sqlite:") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_db_connection() -> bool:
    """
    Check if the database connection is working.
    Returns True if connected, False otherwise.
    """
    try:
        with engine.connect() as connection:
            # Execute a simple query to test the connection
            connection.execute(text("SELECT 1"))
            return True
    except SQLAlchemyError as e:
        print(f"Database connection failed: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error checking database connection: {e}")
        return False


def get_db_connection_info() -> dict:
    """
    Get detailed information about the database connection.
    """
    try:
        with engine.connect() as connection:
            # Test the connection
            result = connection.execute(text("SELECT 1")).fetchone()

            return {
                "connected": True,
                "database_url": DATABASE_URL,
                "engine_info": str(engine.url),
                "test_query_result": result[0] if result else None
            }
    except SQLAlchemyError as e:
        return {
            "connected": False,
            "database_url": DATABASE_URL,
            "engine_info": str(engine.url) if engine else None,
            "error": str(e)
        }
    except Exception as e:
        return {
            "connected": False,
            "database_url": DATABASE_URL,
            "engine_info": None,
            "error": f"Unexpected error: {str(e)}"
        }


DbSession = Annotated[Session, Depends(get_db)]
