"""Observer that reacts on behalf of a Teacher user."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.entities.user import Teacher
from smart_campus.domain.observers.observer import Observer

# Teachers receive all standard campus announcement categories by default.
_DEFAULT_TEACHER_TYPES = frozenset({"exam", "event", "food_menu", "library"})


@dataclass
class TeacherObserver(Observer):
    """
    Listens for announcements and applies teacher-specific handling.

    Teachers may use different notification formatting or filters than students.
    """

    teacher: Teacher
    interested_types: frozenset[str] = field(
        default_factory=lambda: _DEFAULT_TEACHER_TYPES
    )
    on_notify: Callable[[Teacher, Announcement], None] | None = None

    def observer_id(self) -> str:
        return f"teacher-observer:{self.teacher.id}"

    def update(self, announcement: Announcement) -> None:
        if not self._is_interested(announcement):
            return

        if self.on_notify is not None:
            self.on_notify(self.teacher, announcement)

    def _is_interested(self, announcement: Announcement) -> bool:
        return announcement.announcement_type in self.interested_types
