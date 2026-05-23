"""Concrete announcement entity types."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime

from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.entities.enums import AnnouncementType


@dataclass(kw_only=True)
class ExamAnnouncement(Announcement):
    """Exam schedule or room change."""

    exam_date: date
    course_code: str
    room: str

    def __post_init__(self) -> None:
        super().__post_init__()
        self.course_code = self.course_code.strip()
        self.room = self.room.strip()

    @property
    def announcement_type(self) -> str:
        return AnnouncementType.EXAM.value

    def summary(self) -> str:
        return (
            f"[{self.announcement_type}] {self.title} "
            f"({self.course_code} @ {self.room}, {self.exam_date})"
        )


@dataclass(kw_only=True)
class EventAnnouncement(Announcement):
    """Seminar, conference, or campus event."""

    event_date: datetime
    location: str
    speaker: str = ""

    def __post_init__(self) -> None:
        super().__post_init__()
        self.location = self.location.strip()
        self.speaker = self.speaker.strip()

    @property
    def announcement_type(self) -> str:
        return AnnouncementType.EVENT.value

    def summary(self) -> str:
        speaker = f" — {self.speaker}" if self.speaker else ""
        return f"[{self.announcement_type}] {self.title} @ {self.location}{speaker}"


@dataclass(kw_only=True)
class LibraryAnnouncement(Announcement):
    """Library hours or service update."""

    effective_from: date
    hours: str
    building: str = "Main Library"

    def __post_init__(self) -> None:
        super().__post_init__()
        self.hours = self.hours.strip()
        self.building = self.building.strip()

    @property
    def announcement_type(self) -> str:
        return AnnouncementType.LIBRARY.value

    def summary(self) -> str:
        return (
            f"[{self.announcement_type}] {self.building}: "
            f"{self.hours} (from {self.effective_from})"
        )


@dataclass(kw_only=True)
class FoodMenuAnnouncement(Announcement):
    """Cafeteria menu for a given day."""

    menu_date: date
    items: list[str] = field(default_factory=list)
    cafeteria: str = "Central Cafeteria"

    def __post_init__(self) -> None:
        super().__post_init__()
        self.cafeteria = self.cafeteria.strip()
        self.items = [item.strip() for item in self.items if item.strip()]

    @property
    def announcement_type(self) -> str:
        return AnnouncementType.FOOD_MENU.value

    def summary(self) -> str:
        menu_preview = ", ".join(self.items[:3]) if self.items else "see details"
        return f"[{self.announcement_type}] {self.cafeteria} ({self.menu_date}): {menu_preview}"
