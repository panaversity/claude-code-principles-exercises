"""Seed the database with initial data."""

import json
from src.database import SessionLocal
from src.models import User

# BUG: Hardcoded path that only works on Dave's machine
FIXTURE_PATH = "/Users/dave/projects/standup-bot/tests/fixtures/sample-users.json"


def seed():
    db = SessionLocal()
    with open(FIXTURE_PATH) as f:
        users = json.load(f)

    for user_data in users:
        user = User(**user_data)
        db.add(user)

    db.commit()
    print(f"Seeded {len(users)} users")


if __name__ == "__main__":
    seed()
