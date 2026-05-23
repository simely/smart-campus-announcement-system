"""Registry mapping channels to notification strategy classes."""

from __future__ import annotations

from smart_campus.domain.entities.enums import NotificationChannel
from smart_campus.domain.notifications.email_notification import EmailNotification
from smart_campus.domain.notifications.notification import Notification
from smart_campus.domain.notifications.push_notification import PushNotification
from smart_campus.domain.notifications.sms_notification import SMSNotification

NOTIFICATION_TYPES: dict[NotificationChannel, type[Notification]] = {
    NotificationChannel.EMAIL: EmailNotification,
    NotificationChannel.SMS: SMSNotification,
    NotificationChannel.PUSH: PushNotification,
}

__all__ = [
    "EmailNotification",
    "NOTIFICATION_TYPES",
    "PushNotification",
    "SMSNotification",
]
