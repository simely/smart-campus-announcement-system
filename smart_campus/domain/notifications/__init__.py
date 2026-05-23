"""Notification strategies."""

from smart_campus.domain.notifications.email_notification import EmailNotification
from smart_campus.domain.notifications.notification import Notification
from smart_campus.domain.notifications.push_notification import PushNotification
from smart_campus.domain.notifications.sms_notification import SMSNotification

__all__ = [
    "EmailNotification",
    "Notification",
    "PushNotification",
    "SMSNotification",
]
