"""Concrete Subject: publishes announcements to registered observers."""

from __future__ import annotations

from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.observers.observer import Observer
from smart_campus.domain.observers.subject import Subject


class AnnouncementPublisher(Subject):
    """
    Central broadcast point for campus announcements.

  When publish() is called, every subscribed observer receives update().
    """

    def __init__(self) -> None:
        self._observers: list[Observer] = []

    @property
    def subscriber_count(self) -> int:
        return len(self._observers)

    def subscribe(self, observer: Observer) -> None:
        if self._is_subscribed(observer):
            return
        self._observers.append(observer)

    def unsubscribe(self, observer: Observer) -> None:
        self._observers = [
            current
            for current in self._observers
            if current.observer_id() != observer.observer_id()
        ]

    def notify(self, announcement: Announcement) -> None:
        for observer in list(self._observers):
            observer.update(announcement)

    def publish(self, announcement: Announcement) -> None:
        """Publish an announcement and notify all subscribers."""
        self.notify(announcement)

    def clear_subscribers(self) -> None:
        """Remove all observers (useful for tests)."""
        self._observers.clear()

    def _is_subscribed(self, observer: Observer) -> bool:
        target_id = observer.observer_id()
        return any(
            current.observer_id() == target_id for current in self._observers
        )
