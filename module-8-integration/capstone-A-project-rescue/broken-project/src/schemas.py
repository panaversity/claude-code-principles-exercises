"""Pydantic schemas for request/response validation."""

from pydantic import BaseModel, validator
from datetime import datetime
from typing import Optional


class StandupCreate(BaseModel):
    user_id: int
    yesterday: str
    today: str
    blockers: Optional[str] = None
    sprint_id: Optional[int] = None

    @validator("yesterday", "today")
    def not_empty(cls, v):
        if not v.strip():
            raise ValueError("Field cannot be empty")
        return v


class StandupResponse(BaseModel):
    id: int
    user_id: int
    yesterday: str
    today: str
    blockers: Optional[str]
    submitted_at: datetime

    class Config:
        from_attributes = True  # Pydantic v2 style


class UserCreate(BaseModel):
    email: str
    name: str
    slack_id: Optional[str] = None
    team: Optional[str] = "default"
