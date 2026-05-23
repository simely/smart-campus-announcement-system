"""Infrastructure adapter for delivering notifications to the console."""

from __future__ import annotations

from smart_campus.domain.entities.user import User
from smart_campus.domain.notifications.notification import Notification
from smart_campus.infrastructure.singleton.logger import Logger


class ConsoleNotificationSender:
    """
    Sends notifications using each strategy's polymorphic console renderer.

    Application layer should prefer this over calling print from services.
    """

    def __init__(self, logger: Logger | None = None) -> None:
        self._logger = logger or Logger.get_instance()

    def send(self, notification: Notification, user: User, message: str) -> str:
        self._logger.info(
            "Sending %s notification to %s",
            notification.channel.value,
            user.id,
        )
        return notification.send(user, message, to_console=True)
