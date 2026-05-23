"""Observer that reacts on behalf of a Student user."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.entities.user import Student
from smart_campus.domain.observers.observer import Observer

# Announcement types students are interested in by default.
_DEFAULT_STUDENT_TYPES = frozenset({"exam", "event", "food_menu", "library"})


@dataclass
class StudentObserver(Observer):
    """
    Listens for announcements and applies student-specific handling.

    Notification delivery is delegated to an injected callback so this class
    stays free of infrastructure concerns (console, email, etc.).
    """

    student: Student
    interested_types: frozenset[str] = field(
        default_factory=lambda: _DEFAULT_STUDENT_TYPES
    )
    on_notify: Callable[[Student, Announcement], None] | None = None

    def observer_id(self) -> str:
        return f"student-observer:{self.student.id}"

    def update(self, announcement: Announcement) -> None:
        if not self._is_interested(announcement):
            return

        if self.on_notify is not None:
            self.on_notify(self.student, announcement)

    def _is_interested(self, announcement: Announcement) -> bool:
        return announcement.announcement_type in self.interested_types
