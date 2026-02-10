"""Database models for Standup Bot."""

from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)
    slack_id = Column(String, unique=True)
    team = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    standups = relationship("Standup", back_populates="user")


class Standup(Base):
    __tablename__ = "standups"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    yesterday = Column(Text)
    today = Column(Text)
    blockers = Column(Text)
    submitted_at = Column(DateTime, default=datetime.utcnow)
    sprint_id = Column(Integer, ForeignKey("sprints.id"))

    user = relationship("User", back_populates="standups")
    sprint = relationship("Sprint", back_populates="standups")


class Sprint(Base):
    __tablename__ = "sprints"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    goals = Column(Text)

    standups = relationship("Standup", back_populates="sprint")


# NOTE: Claude added this model in session 4 but we're not sure if it's used
class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("team_members.id"))  # Wrong table reference!
    message = Column(Text)
    sent_at = Column(DateTime, default=datetime.utcnow)
    channel = Column(String, default="slack")
