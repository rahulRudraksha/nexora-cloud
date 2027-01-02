from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings


# Create the SQLAlchemy engine for PostgreSQL.
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)


# Create a reusable database session factory.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# Base class for all SQLAlchemy database models.
class Base(DeclarativeBase):
    pass


# Provide a database session and close it after use.
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()