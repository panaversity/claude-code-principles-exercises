"""Database configuration."""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# BUG: Falls back to SQLite but models use PostgreSQL-specific features
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./standup.db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
