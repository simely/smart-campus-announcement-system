"""Subject role in the Observer pattern."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from smart_campus.domain.entities.announcement import Announcement
    from smart_campus.domain.observers.observer import Observer


class Subject(ABC):
    """
    Observable component that maintains subscribers and broadcasts events.

    GoF name: Subject. This project exposes subscribe/unsubscribe/notify.
    """

    @abstractmethod
    def subscribe(self, observer: Observer) -> None:
        """Register an observer to receive future announcements."""

    @abstractmethod
    def unsubscribe(self, observer: Observer) -> None:
        """Remove a previously registered observer."""

    @abstractmethod
    def notify(self, announcement: Announcement) -> None:
        """Push an announcement to all current subscribers."""
