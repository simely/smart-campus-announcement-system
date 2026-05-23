"""Notification strategy hierarchy."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import TYPE_CHECKING

from smart_campus.domain.entities.enums import NotificationChannel

if TYPE_CHECKING:
    from smart_campus.domain.entities.user import User


class Notification(ABC):
    """
    Delivery channel strategy for user notifications.

    Subclasses define channel-specific formatting and console rendering.
    """

    @property
    @abstractmethod
    def channel(self) -> NotificationChannel:
        """Channel identifier used by NotificationFactory."""

    @abstractmethod
    def format_message(self, user: User, message: str) -> str:
        """Build the channel-specific notification payload."""

    @abstractmethod
    def render_console(self, user: User, message: str) -> None:
        """Print a channel-specific simulation to the console."""

    def send(
        self,
        user: User,
        message: str,
        *,
        deliver: Callable[[str], None] | None = None,
        to_console: bool = True,
    ) -> str:
        """
        Format and deliver a notification.

        When `deliver` is omitted and `to_console` is True, uses polymorphic
        `render_console()` so each channel prints a distinct layout.
        """
        payload = self.format_message(user, message)

        if deliver is not None:
            deliver(payload)
        elif to_console:
            self.render_console(user, message)

        return payload
