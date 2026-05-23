"""Dispatches announcements to users via their preferred notification channels."""

from __future__ import annotations

from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.entities.enums import NotificationChannel
from smart_campus.domain.entities.user import User
from smart_campus.domain.factories.notification_factory import NotificationFactory
from smart_campus.infrastructure.console.console_notification_sender import (
    ConsoleNotificationSender,
)
from smart_campus.infrastructure.singleton.logger import Logger


class NotificationDispatcher:
    """
    Uses NotificationFactory to build channel strategies and delivers them.

    Logger records each dispatch; console sender renders channel-specific output.
    """

    def __init__(
        self,
        console_sender: ConsoleNotificationSender | None = None,
        logger: Logger | None = None,
    ) -> None:
        self._console_sender = console_sender or ConsoleNotificationSender()
        self._logger = logger or Logger.get_instance()

    def dispatch(self, user: User, announcement: Announcement) -> None:
        """Send an announcement to all channels in the user's preferences."""
        if not user.notification_preferences:
            self._logger.warning(
                "User %s has no notification preferences; skipping dispatch",
                user.id,
            )
            return

        message = announcement.summary()
        self._logger.info(
            "Dispatching announcement %s to user %s (%s) via %s",
            announcement.id,
            user.id,
            user.role.value,
            ", ".join(channel.value for channel in user.notification_preferences),
        )

        for channel in user.notification_preferences:
            self._dispatch_channel(user, announcement, channel, message)

    def _dispatch_channel(
        self,
        user: User,
        announcement: Announcement,
        channel: NotificationChannel,
        message: str,
    ) -> None:
        notification = NotificationFactory.create(channel)
        self._logger.info(
            "Created %s notification for user %s",
            notification.channel.value,
            user.id,
        )
        self._console_sender.send(notification, user, message)
