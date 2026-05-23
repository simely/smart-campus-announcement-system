"""Infrastructure layer: technical adapters and cross-cutting concerns."""

from smart_campus.infrastructure.console.console_notification_sender import (
    ConsoleNotificationSender,
)
from smart_campus.infrastructure.singleton.logger import Logger

__all__ = ["ConsoleNotificationSender", "Logger"]
