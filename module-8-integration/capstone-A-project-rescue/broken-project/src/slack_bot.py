"""Slack integration for standup reminders."""

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import os

# BUG: Uses hardcoded token instead of config
client = WebClient(token="FAKE-hardcoded-token-should-use-env-var")


def send_reminder(channel: str, message: str):
    """Send a reminder message to a Slack channel."""
    try:
        response = client.chat_postMessage(
            channel=channel,
            text=message,
            blocks=[
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f":memo: *Daily Standup Reminder*\n{message}"
                    }
                }
            ]
        )
        return response
    except SlackApiError as e:
        print(f"Slack error: {e.response['error']}")
        return None


def send_weekly_summary(channel: str, report_data: dict):
    """Send weekly summary to Slack."""
    # TODO: Implement this - Claude started it but session ended
    pass


def get_channel_members(channel: str):
    """Get all members of a Slack channel."""
    try:
        response = client.conversations_members(channel=channel)
        return response["members"]
    except SlackApiError:
        return []
