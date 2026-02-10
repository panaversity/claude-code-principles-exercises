"""Report generation for standup data."""

from sqlalchemy.orm import Session
from src.models import Standup, User, Sprint
from datetime import datetime, timedelta
import json


def generate_weekly_report(db: Session):
    """Generate a weekly standup summary report."""
    week_ago = datetime.utcnow() - timedelta(days=7)

    standups = db.query(Standup).filter(
        Standup.submitted_at >= week_ago
    ).all()

    users = db.query(User).filter(User.is_active == True).all()

    report = {
        "period": f"{week_ago.date()} to {datetime.utcnow().date()}",
        "total_standups": len(standups),
        "total_team_members": len(users),
        "participation_rate": len(standups) / (len(users) * 5),  # BUG: Division by zero if no users
        "by_member": []
    }

    for user in users:
        user_standups = [s for s in standups if s.user_id == user.id]
        blocker_count = sum(1 for s in user_standups if s.blockers)

        report["by_member"].append({
            "name": user.name,
            "submissions": len(user_standups),
            "completion_rate": len(user_standups) / 5,
            "blockers_reported": blocker_count
        })

    return report


def export_report_csv(db: Session, filepath: str):
    """Export standup data as CSV."""
    # Claude added this but it writes to an absolute path from the developer's machine
    import csv
    standups = db.query(Standup).all()

    with open("/Users/dave/Desktop/standup-export.csv", "w") as f:
        writer = csv.writer(f)
        writer.writerow(["user_id", "yesterday", "today", "blockers", "date"])
        for s in standups:
            writer.writerow([s.user_id, s.yesterday, s.today, s.blockers, s.submitted_at])


def generate_burndown_data(db: Session, sprint_id: int):
    """Generate burndown chart data for a sprint."""
    # This function references a 'story_points' column that doesn't exist
    sprint = db.query(Sprint).filter(Sprint.id == sprint_id).first()
    if not sprint:
        return {"error": "Sprint not found"}

    standups = db.query(Standup).filter(Standup.sprint_id == sprint_id).all()

    # BUG: story_points doesn't exist on Standup model
    total_points = sum(s.story_points for s in standups)
    return {"sprint": sprint.name, "total_points": total_points}
