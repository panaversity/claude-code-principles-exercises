"""Tests for user management."""
from src.userManager import createUser, getUserProfile, validateEmail, deactivateUser
from src.dataAccess import getUserById, findUserByEmail, getAllUsers
from src.reportGenerator import generateUserReport, formatReportAsText


def test_createUser():
    user = createUser("Ali Khan", "ali@example.com")
    assert user["name"] == "Ali Khan"
    assert user["email"] == "ali@example.com"
    assert user["role"] == "member"


def test_validateEmail():
    assert validateEmail("test@example.com") == True
    assert validateEmail("invalid") == False
    assert validateEmail("no@domain") == False


def test_getUserProfile():
    user = createUser("Sara Malik", "sara@example.com")
    profile = getUserProfile(user["id"])
    assert profile["displayName"] == "Sara M."


def test_deactivateUser():
    user = createUser("Test User", "test@example.com")
    deactivateUser(user["id"])
    updated = getUserById(user["id"])
    assert updated["isActive"] == False


def test_generateReport():
    createUser("User A", "a@example.com", role="admin")
    createUser("User B", "b@example.com", role="member")
    report = generateUserReport()
    assert report["totalUsers"] >= 2
    assert "admin" in report["usersByRole"]


def test_formatReport():
    report = {"totalUsers": 5, "activeUsers": 4, "usersByRole": {"admin": ["Ali"], "member": ["Sara", "Bilal"]}}
    text = formatReportAsText(report)
    assert "Total Users: 5" in text
    assert "admin: Ali" in text
