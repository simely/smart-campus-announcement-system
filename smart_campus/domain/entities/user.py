"""User entity hierarchy: base account and role-specific subtypes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Iterable

from smart_campus.domain.entities.enums import NotificationChannel, UserRole


@dataclass(kw_only=True)
class User(ABC):
    """
    Base campus user.

    Holds identity, contact data, and notification preferences shared by all roles.
    """

    id: str
    name: str
    email: str
    notification_preferences: list[NotificationChannel] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.id = self.id.strip()
        self.name = self.name.strip()
        self.email = self.email.strip()

        if not self.id:
            raise ValueError("User id cannot be empty.")
        if not self.name:
            raise ValueError("User name cannot be empty.")
        if not self.email:
            raise ValueError("User email cannot be empty.")

        self.notification_preferences = _normalize_channels(
            self.notification_preferences
        )

    @property
    @abstractmethod
    def role(self) -> UserRole:
        """Role discriminator for polymorphic handling."""

    def prefers_channel(self, channel: NotificationChannel) -> bool:
        """Return True if the user opted in to the given channel."""
        return channel in self.notification_preferences

    def primary_channel(self) -> NotificationChannel | None:
        """Return the first preferred channel, if any."""
        if not self.notification_preferences:
            return None
        return self.notification_preferences[0]

    def display_label(self) -> str:
        """Human-readable label for logs and console output."""
        return f"{self.name} ({self.role.value})"

    def __str__(self) -> str:
        return self.display_label()


@dataclass(kw_only=True)
class Student(User):
    """Student account with academic identifiers."""

    student_id: str
    department: str

    def __post_init__(self) -> None:
        super().__post_init__()
        self.student_id = self.student_id.strip()
        self.department = self.department.strip()

        if not self.student_id:
            raise ValueError("Student id cannot be empty.")
        if not self.department:
            raise ValueError("Department cannot be empty.")

    @property
    def role(self) -> UserRole:
        return UserRole.STUDENT

    def display_label(self) -> str:
        return f"{super().display_label()} - {self.department}"


@dataclass(kw_only=True)
class Teacher(User):
    """Teacher account with staff identifiers."""

    employee_id: str
    title: str

    def __post_init__(self) -> None:
        super().__post_init__()
        self.employee_id = self.employee_id.strip()
        self.title = self.title.strip()

        if not self.employee_id:
            raise ValueError("Employee id cannot be empty.")
        if not self.title:
            raise ValueError("Title cannot be empty.")

    @property
    def role(self) -> UserRole:
        return UserRole.TEACHER

    def display_label(self) -> str:
        return f"{super().display_label()} - {self.title}"


def _normalize_channels(
    channels: Iterable[NotificationChannel],
) -> list[NotificationChannel]:
    """Deduplicate channels while preserving order."""
    seen: set[NotificationChannel] = set()
    normalized: list[NotificationChannel] = []

    for channel in channels:
        if channel not in seen:
            seen.add(channel)
            normalized.append(channel)

    return normalized
