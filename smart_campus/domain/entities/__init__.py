"""Domain entities."""

from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.entities.announcement_types import (
    EventAnnouncement,
    ExamAnnouncement,
    FoodMenuAnnouncement,
    LibraryAnnouncement,
)
from smart_campus.domain.entities.enums import (
    AnnouncementType,
    NotificationChannel,
    UserRole,
)
from smart_campus.domain.entities.user import Student, Teacher, User

__all__ = [
    "Announcement",
    "AnnouncementType",
    "EventAnnouncement",
    "ExamAnnouncement",
    "FoodMenuAnnouncement",
    "LibraryAnnouncement",
    "NotificationChannel",
    "User",
    "UserRole",
    "Student",
    "Teacher",
]
