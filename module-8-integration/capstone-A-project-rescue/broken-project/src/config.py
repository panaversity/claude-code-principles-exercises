"""Application configuration."""

import os
from pydantic import BaseModel


class Settings(BaseModel):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./standup.db")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "dev-secret")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    SLACK_ENABLED: bool = True
    SLACK_BOT_TOKEN: str = os.getenv("SLACK_BOT_TOKEN", "")
    REMINDER_CRON: str = "0 9 * * 1-5"  # 9 AM weekdays
    REPORT_DAY: str = "friday"
    MAX_STANDUP_LENGTH: int = 500
    TEAM_TIMEZONE: str = "UTC"


settings = Settings()
