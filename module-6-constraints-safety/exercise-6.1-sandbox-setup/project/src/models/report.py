"""Report data models."""
from pydantic import BaseModel
from datetime import datetime


class Report(BaseModel):
    id: int
    title: str
    created_at: datetime
    status: str
