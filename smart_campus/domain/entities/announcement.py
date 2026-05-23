"""Announcement entity hierarchy (base type for Observer notifications)."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Announcement(ABC):
    """Base campus announcement published to subscribed observers."""

    id: str
    title: str
    content: str
    created_at: datetime

    def __post_init__(self) -> None:
        self.id = self.id.strip()
        self.title = self.title.strip()
        self.content = self.content.strip()

        if not self.id:
            raise ValueError("Announcement id cannot be empty.")
        if not self.title:
            raise ValueError("Announcement title cannot be empty.")

    @property
    @abstractmethod
    def announcement_type(self) -> str:
        """Machine-readable announcement category (e.g. exam, event)."""

    def summary(self) -> str:
        """Short text used in notifications."""
        return f"[{self.announcement_type}] {self.title}"
