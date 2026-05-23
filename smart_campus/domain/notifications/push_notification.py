"""Mobile push channel notification."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from smart_campus.domain.entities.enums import NotificationChannel
from smart_campus.domain.notifications.notification import Notification

if TYPE_CHECKING:
    from smart_campus.domain.entities.user import User


@dataclass(frozen=True, slots=True)
class PushNotification(Notification):
    """Simulates a push notification on the campus mobile app."""

    app_name: str = "Smart Campus"

    @property
    def channel(self) -> NotificationChannel:
        return NotificationChannel.PUSH

    def _device_token(self, user: User) -> str:
        return f"device://campus-app/users/{user.id}"

    def format_message(self, user: User, message: str) -> str:
        preview = message if len(message) <= 80 else f"{message[:77]}..."
        return (
            f"Push [{self.app_name}] → {self._device_token(user)}\n"
            f"Title: New campus announcement\n"
            f"Body: {preview}"
        )

    def render_console(self, user: User, message: str) -> None:
        preview = message if len(message) <= 60 else f"{message[:57]}..."
        print()
        print("  🔔  PUSH NOTIFICATION")
        print("  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"  App     : {self.app_name}")
        print(f"  Device  : {self._device_token(user)}")
        print(f"  User    : {user.display_label()}")
        print("  ─────────────────────────────────────────────")
        print("  ┌─────────────────────────────────────────┐")
        print("  │ 🏫 New campus announcement              │")
        print(f"  │ {preview:<39} │")
        print("  └─────────────────────────────────────────┘")
        print("  [ Tap to open in app ]")
        print()
