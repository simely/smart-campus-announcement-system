"""Domain enumerations for user and notification concepts."""

from enum import Enum


class UserRole(str, Enum):
    """Campus account role."""

    STUDENT = "student"
    TEACHER = "teacher"


class NotificationChannel(str, Enum):
    """Supported notification delivery channels."""

    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"


class AnnouncementType(str, Enum):
    """Supported campus announcement categories."""

    EXAM = "exam"
    EVENT = "event"
    LIBRARY = "library"
    FOOD_MENU = "food_menu"
