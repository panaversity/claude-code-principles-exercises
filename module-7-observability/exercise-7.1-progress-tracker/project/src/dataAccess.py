"""Data access layer -- mock database operations."""

_mockDb = {}
_nextId = 1


def getUserById(userId):
    """Fetch user by ID."""
    return _mockDb.get(userId)


def saveUser(userData):
    """Save or update user."""
    global _nextId
    if "id" not in userData:
        userData["id"] = _nextId
        _nextId += 1
    _mockDb[userData["id"]] = userData
    return userData


def deleteUserRecord(userId):
    """Hard delete user record."""
    if userId in _mockDb:
        del _mockDb[userId]
        return True
    return False


def getAllUsers(filterActive=True):
    """Get all users, optionally filtering active only."""
    users = list(_mockDb.values())
    if filterActive:
        users = [u for u in users if u.get("isActive", True)]
    return users


def findUserByEmail(email):
    """Find user by email address."""
    for user in _mockDb.values():
        if user.get("email") == email:
            return user
    return None
