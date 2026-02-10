"""Standup Bot - Main Application"""

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database import get_db, engine
from src.models import Base
from src.routes import router
from src.slack_bot import send_reminder
from src.reports import generate_weekly_report
import src.analytics  # noqa: F401 - registers analytics routes

app = FastAPI(title="Standup Bot", version="2.0.0")

# Create tables on startup
Base.metadata.create_all(bind=engine)

app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "healthy", "version": "2.0.0"}


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup."""
    from src.config import settings
    if settings.SLACK_ENABLED:
        print("Slack integration enabled")
    print(f"Running in {settings.ENVIRONMENT} mode")
