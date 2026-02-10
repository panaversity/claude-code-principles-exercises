"""Report generation module."""
from .dataAccess import getAllUsers


def generateUserReport(includeInactive=False):
    """Generate a summary report of all users."""
    users = getAllUsers(filterActive=not includeInactive)
    report = {
        "totalUsers": len(users),
        "activeUsers": len([u for u in users if u.get("isActive", True)]),
        "usersByRole": groupByRole(users),
    }
    return report


def groupByRole(users):
    """Group users by their role."""
    roleGroups = {}
    for user in users:
        role = user.get("role", "unknown")
        if role not in roleGroups:
            roleGroups[role] = []
        roleGroups[role].append(user["name"])
    return roleGroups


def formatReportAsText(report):
    """Format report as plain text."""
    lines = []
    lines.append(f"Total Users: {report['totalUsers']}")
    lines.append(f"Active Users: {report['activeUsers']}")
    lines.append("")
    lines.append("Users by Role:")
    for role, names in report["usersByRole"].items():
        lines.append(f"  {role}: {', '.join(names)}")
    return "\n".join(lines)
