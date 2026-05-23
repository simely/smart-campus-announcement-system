"""Email channel notification."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from smart_campus.domain.entities.enums import NotificationChannel
from smart_campus.domain.notifications.notification import Notification

if TYPE_CHECKING:
    from smart_campus.domain.entities.user import User


@dataclass(frozen=True, slots=True)
class EmailNotification(Notification):
    """Simulates an email sent through the campus mail gateway."""

    subject_prefix: str = "Smart Campus"

    @property
    def channel(self) -> NotificationChannel:
        return NotificationChannel.EMAIL

    def format_message(self, user: User, message: str) -> str:
        subject = f"{self.subject_prefix} | {user.display_label()}"
        return (
            f"Subject: {subject}\n"
            f"To: {user.email}\n"
            f"From: noreply@smartcampus.edu\n"
            f"---\n"
            f"{message}"
        )

    def render_console(self, user: User, message: str) -> None:
        border = "═" * 52
        print(border)
        print("  📧  EMAIL NOTIFICATION")
        print(border)
        print(f"  From   : noreply@smartcampus.edu")
        print(f"  To     : {user.email}")
        print(f"  User   : {user.display_label()}")
        print(f"  Subject: {self.subject_prefix} — Campus Update")
        print("  " + "─" * 48)
        print(f"  {message}")
        print(border)
        print()
