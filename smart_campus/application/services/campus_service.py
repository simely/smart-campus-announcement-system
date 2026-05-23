"""Application service orchestrating users, observers, and announcement publishing."""

from __future__ import annotations

from smart_campus.application.services.notification_dispatcher import (
    NotificationDispatcher,
)
from smart_campus.domain.entities.announcement import Announcement
from smart_campus.domain.entities.user import Student, Teacher, User
from smart_campus.domain.factories.announcement_factory import AnnouncementFactory
from smart_campus.domain.observers.announcement_publisher import AnnouncementPublisher
from smart_campus.domain.observers.student_observer import StudentObserver
from smart_campus.domain.observers.teacher_observer import TeacherObserver
from smart_campus.infrastructure.singleton.logger import Logger


class CampusService:
    """Wires domain patterns into cohesive use cases for the Smart Campus system."""

    def __init__(
        self,
        publisher: AnnouncementPublisher | None = None,
        dispatcher: NotificationDispatcher | None = None,
        logger: Logger | None = None,
    ) -> None:
        self._publisher = publisher or AnnouncementPublisher()
        self._dispatcher = dispatcher or NotificationDispatcher()
        self._logger = logger or Logger.get_instance()
        self._users: dict[str, User] = {}

    @property
    def publisher(self) -> AnnouncementPublisher:
        return self._publisher

    def register_student(self, student: Student) -> StudentObserver:
        """Store student, attach StudentObserver to the announcement publisher."""
        self._users[student.id] = student
        observer = StudentObserver(
            student=student,
            on_notify=self._handle_student_notification,
        )
        self._publisher.subscribe(observer)
        self._logger.info(
            "Student registered and subscribed: %s (%s)",
            student.id,
            student.display_label(),
        )
        return observer

    def register_teacher(self, teacher: Teacher) -> TeacherObserver:
        """Store teacher, attach TeacherObserver to the announcement publisher."""
        self._users[teacher.id] = teacher
        observer = TeacherObserver(
            teacher=teacher,
            on_notify=self._handle_teacher_notification,
        )
        self._publisher.subscribe(observer)
        self._logger.info(
            "Teacher registered and subscribed: %s (%s)",
            teacher.id,
            teacher.display_label(),
        )
        return observer

    def create_announcement(self, announcement_type: str, **kwargs: object) -> Announcement:
        """Factory Method: build a typed announcement instance."""
        announcement = AnnouncementFactory.create(announcement_type, **kwargs)
        self._logger.info(
            "Announcement created via factory: type=%s id=%s",
            announcement.announcement_type,
            announcement.id,
        )
        return announcement

    def publish(self, announcement: Announcement) -> None:
        """Publish announcement; Observer pattern notifies all subscribers."""
        self._logger.info(
            "Publishing announcement id=%s title=%r",
            announcement.id,
            announcement.title,
        )
        self._publisher.publish(announcement)
        self._logger.info("Publish complete for announcement id=%s", announcement.id)

    def create_and_publish(self, announcement_type: str, **kwargs: object) -> Announcement:
        """Create an announcement with the factory and publish it."""
        announcement = self.create_announcement(announcement_type, **kwargs)
        self.publish(announcement)
        return announcement

    def _handle_student_notification(
        self, student: Student, announcement: Announcement
    ) -> None:
        self._logger.info(
            "StudentObserver notified: user=%s announcement=%s",
            student.id,
            announcement.id,
        )
        self._dispatcher.dispatch(student, announcement)

    def _handle_teacher_notification(
        self, teacher: Teacher, announcement: Announcement
    ) -> None:
        self._logger.info(
            "TeacherObserver notified: user=%s announcement=%s",
            teacher.id,
            announcement.id,
        )
        self._dispatcher.dispatch(teacher, announcement)
