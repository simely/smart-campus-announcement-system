"""Factory for creating typed campus announcements."""

from __future__ import annotations

from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.entities.announcement_types import (
    EventAnnouncement,
    ExamAnnouncement,
    FoodMenuAnnouncement,
    LibraryAnnouncement,
)
from smart_campus.domain.entities.enums import AnnouncementType
from smart_campus.domain.factories.registry import RegistryFactory


class AnnouncementFactory(RegistryFactory[Announcement]):
    """
    Central entry point for announcement object creation.

    Usage:
        AnnouncementFactory.create("exam", id="...", title="...", ...)
        AnnouncementFactory.create(AnnouncementType.EVENT, ...)
    """

    @classmethod
    def create(cls, key: object, **kwargs: object) -> Announcement:
        normalized = key.value if isinstance(key, AnnouncementType) else key
        return super().create(normalized, **kwargs)

    @classmethod
    def create_from_enum(
        cls, announcement_type: AnnouncementType, **kwargs: object
    ) -> Announcement:
        return cls.create(announcement_type, **kwargs)


def _register_announcements() -> None:
    mapping: dict[AnnouncementType, type[Announcement]] = {
        AnnouncementType.EXAM: ExamAnnouncement,
        AnnouncementType.EVENT: EventAnnouncement,
        AnnouncementType.LIBRARY: LibraryAnnouncement,
        AnnouncementType.FOOD_MENU: FoodMenuAnnouncement,
    }
    for announcement_type, announcement_cls in mapping.items():
        AnnouncementFactory.register(announcement_type.value, announcement_cls)


_register_announcements()
