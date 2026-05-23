"""Observer role in the Observer pattern."""

from __future__ import annotations

from abc import ABC, abstractmethod

from smart_campus.domain.entities.announcement import Announcement


class Observer(ABC):
    """
    Subscriber that reacts when a new announcement is published.

    Concrete observers (StudentObserver, TeacherObserver) encapsulate
    role-specific notification behavior without polluting User entities.
    """

    @abstractmethod
    def update(self, announcement: Announcement) -> None:
        """Handle a newly published announcement."""

    @abstractmethod
    def observer_id(self) -> str:
        """Stable identifier used for logging and duplicate detection."""
