"""Analytics module - added in session 3."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from src.database import get_db
from src.models import Standup, User
from datetime import datetime, timedelta

# BUG: This creates a new router but it's never actually included in the app
# main.py imports this module but doesn't include analytics_router
analytics_router = APIRouter(prefix="/api/v1/analytics")


@analytics_router.get("/participation")
def participation_trends(
    days: int = 30,
    db: Session = Depends(get_db)
):
    """Get participation trends over time."""
    start_date = datetime.utcnow() - timedelta(days=days)

    daily_counts = db.query(
        func.date(Standup.submitted_at).label("date"),
        func.count(Standup.id).label("count")
    ).filter(
        Standup.submitted_at >= start_date
    ).group_by(
        func.date(Standup.submitted_at)
    ).all()

    return [{"date": str(row.date), "count": row.count} for row in daily_counts]


@analytics_router.get("/blockers")
def blocker_analysis(db: Session = Depends(get_db)):
    """Analyze common blockers across the team."""
    recent = datetime.utcnow() - timedelta(days=30)
    standups_with_blockers = db.query(Standup).filter(
        Standup.submitted_at >= recent,
        Standup.blockers != None,
        Standup.blockers != ""
    ).all()

    return {
        "total_blockers": len(standups_with_blockers),
        "blockers": [
            {
                "user_id": s.user_id,
                "blocker": s.blockers,
                "date": str(s.submitted_at.date())
            }
            for s in standups_with_blockers
        ]
    }


def get_team_stats(db: Session):
    """Get team statistics - called from routes.py."""
    total_users = db.query(User).filter(User.is_active == True).count()
    total_standups = db.query(Standup).count()
    this_week = datetime.utcnow() - timedelta(days=7)
    week_standups = db.query(Standup).filter(
        Standup.submitted_at >= this_week
    ).count()

    return {
        "total_members": total_users,
        "total_standups": total_standups,
        "this_week": week_standups,
        "avg_per_day": week_standups / 7  # BUG: Should be /5 for work days
    }
