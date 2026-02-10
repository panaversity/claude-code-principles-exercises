"""User management module."""
from .dataAccess import getUserById, saveUser, deleteUserRecord


def createUser(name, email, role="member"):
    """Create a new user with validation."""
    if not validateEmail(email):
        raise ValueError(f"Invalid email: {email}")
    user = {"name": name, "email": email, "role": role}
    return saveUser(user)


def validateEmail(email):
    """Basic email validation."""
    return "@" in email and "." in email.split("@")[1]


def getUserProfile(userId):
    """Get user profile with formatted display name."""
    user = getUserById(userId)
    if not user:
        return None
    user["displayName"] = formatDisplayName(user["name"])
    return user


def formatDisplayName(name):
    """Format name for display."""
    parts = name.strip().split()
    if len(parts) >= 2:
        return f"{parts[0]} {parts[-1][0]}."
    return name


def deactivateUser(userId):
    """Soft-delete a user."""
    user = getUserById(userId)
    if not user:
        raise ValueError(f"User not found: {userId}")
    user["isActive"] = False
    return saveUser(user)
