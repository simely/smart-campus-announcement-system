"""SMS channel notification."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from smart_campus.domain.entities.enums import NotificationChannel
from smart_campus.domain.notifications.notification import Notification

if TYPE_CHECKING:
    from smart_campus.domain.entities.user import User

_SMS_MAX_LENGTH = 160


@dataclass(frozen=True, slots=True)
class SMSNotification(Notification):
    """Simulates a short SMS alert."""

    @property
    def channel(self) -> NotificationChannel:
        return NotificationChannel.SMS

    def _phone_number(self, user: User) -> str:
        suffix = user.id[-4:].zfill(4)
        return f"+90-555-{suffix}"

    def format_message(self, user: User, message: str) -> str:
        body = message[:_SMS_MAX_LENGTH]
        return f"SMS to {self._phone_number(user)}: {body}"

    def render_console(self, user: User, message: str) -> None:
        body = message[:_SMS_MAX_LENGTH]
        length = len(body)
        print("┌──────────────────────────────────────────────┐")
        print("│  📱  SMS NOTIFICATION                        │")
        print("├──────────────────────────────────────────────┤")
        print(f"│  To      : {self._phone_number(user):<37}│")
        print(f"│  User    : {user.name[:37]:<37}│")
        print(f"│  Chars   : {length}/{_SMS_MAX_LENGTH:<33}│")
        print("├──────────────────────────────────────────────┤")
        print(f"│  {body[:42]:<42}│")
        if len(body) > 42:
            print(f"│  {body[42:84]:<42}│")
        print("└──────────────────────────────────────────────┘")
        print()
