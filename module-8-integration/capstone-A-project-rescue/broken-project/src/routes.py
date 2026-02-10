"""API routes for Standup Bot."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import User, Standup, Sprint
from src.schemas import StandupCreate, StandupResponse, UserCreate
from datetime import datetime, timedelta
from typing import List

router = APIRouter(prefix="/api/v1")


@router.post("/standups", response_model=StandupResponse)
def create_standup(standup: StandupCreate, db: Session = Depends(get_db)):
    """Submit a daily standup."""
    user = db.query(User).filter(User.id == standup.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Check if user already submitted today
    today = datetime.utcnow().date()
    existing = db.query(Standup).filter(
        Standup.user_id == standup.user_id,
        Standup.submitted_at >= today
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Already submitted today")

    db_standup = Standup(**standup.dict())
    db.add(db_standup)
    db.commit()
    db.refresh(db_standup)
    return db_standup


@router.get("/standups/today", response_model=List[StandupResponse])
def get_today_standups(db: Session = Depends(get_db)):
    """Get all standups for today."""
    today = datetime.utcnow().date()
    standups = db.query(Standup).filter(
        Standup.submitted_at >= today
    ).all()
    return standups


@router.get("/standups/missing")
def get_missing_standups(db: Session = Depends(get_db)):
    """Get team members who haven't submitted today."""
    today = datetime.utcnow().date()
    submitted_ids = [
        s.user_id for s in
        db.query(Standup).filter(Standup.submitted_at >= today).all()
    ]
    missing = db.query(User).filter(
        User.is_active == True,
        User.id.notin_(submitted_ids) if submitted_ids else True
    ).all()
    return [{"id": u.id, "name": u.name, "email": u.email} for u in missing]


@router.post("/users", response_model=dict)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new team member."""
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return {"id": db_user.id, "name": db_user.name}


@router.get("/reports/weekly")
def weekly_report(db: Session = Depends(get_db)):
    """Generate weekly standup report."""
    from src.reports import generate_weekly_report
    return generate_weekly_report(db)


@router.get("/team/stats")
def team_stats(db: Session = Depends(get_db)):
    """Get team participation stats."""
    from src.analytics import get_team_stats
    return get_team_stats(db)
