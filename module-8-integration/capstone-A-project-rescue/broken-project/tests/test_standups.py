"""Tests for standup endpoints."""

import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.database import get_db, SessionLocal
from src.models import Base, User
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# BUG: Tests use the production database URL from .env instead of a test database!
# There's no test database configuration or fixture isolation

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_standup():
    # This test will fail because there's no user with id=1 in a fresh database
    response = client.post("/api/v1/standups", json={
        "user_id": 1,
        "yesterday": "Worked on feature X",
        "today": "Continue feature X",
        "blockers": None
    })
    assert response.status_code == 200


def test_get_today_standups():
    response = client.get("/api/v1/standups/today")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_user():
    response = client.post("/api/v1/users", json={
        "email": "test@example.com",
        "name": "Test User",
        "team": "engineering"
    })
    assert response.status_code == 200


def test_missing_standups():
    response = client.get("/api/v1/standups/missing")
    assert response.status_code == 200


def test_weekly_report():
    # This test will crash due to division by zero if no users exist
    response = client.get("/api/v1/reports/weekly")
    assert response.status_code == 200


# Claude wrote these tests but they reference endpoints that don't exist
def test_analytics_participation():
    response = client.get("/api/v1/analytics/participation")
    assert response.status_code == 200


def test_analytics_blockers():
    response = client.get("/api/v1/analytics/blockers")
    assert response.status_code == 200
