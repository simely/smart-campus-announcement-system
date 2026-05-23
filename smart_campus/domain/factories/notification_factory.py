"""Factory for creating notification channel strategies."""

from __future__ import annotations

from smart_campus.domain.entities.enums import NotificationChannel
from smart_campus.domain.factories.registry import RegistryFactory
from smart_campus.domain.notifications.channel_notifications import (
    NOTIFICATION_TYPES,
)
from smart_campus.domain.notifications.notification import Notification


class NotificationFactory(RegistryFactory[Notification]):
    """
    Builds the correct Notification implementation for a delivery channel.

    Usage:
        NotificationFactory.create("email")
        NotificationFactory.create(NotificationChannel.SMS)
    """

    @classmethod
    def create(cls, key: object, **kwargs: object) -> Notification:
        normalized = cls._normalize_key(key)
        return super().create(normalized, **kwargs)

    @classmethod
    def create_for_user_channel(
        cls, channel: NotificationChannel
    ) -> Notification:
        return cls.create(channel)

    @staticmethod
    def _normalize_key(key: object) -> NotificationChannel:
        if isinstance(key, NotificationChannel):
            return key
        if isinstance(key, str):
            return NotificationChannel(key)
        raise TypeError(
            f"Channel key must be str or NotificationChannel, got {type(key)!r}"
        )


def _register_notifications() -> None:
    for channel, notification_cls in NOTIFICATION_TYPES.items():
        NotificationFactory.register(channel, notification_cls)


_register_notifications()
