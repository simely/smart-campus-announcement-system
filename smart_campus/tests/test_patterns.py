"""Design pattern verification tests for Smart Campus."""

from __future__ import annotations

import threading
from datetime import date, datetime, timezone

from smart_campus.domain.entities import NotificationChannel, Student, Teacher
from smart_campus.domain.entities.announcement_types import ExamAnnouncement
from smart_campus.domain.factories import AnnouncementFactory, NotificationFactory
from smart_campus.domain.notifications import EmailNotification, PushNotification, SMSNotification
from smart_campus.domain.observers import AnnouncementPublisher, StudentObserver, TeacherObserver
from smart_campus.infrastructure.singleton.logger import Logger


def test_singleton_logger_single_instance() -> None:
    Logger.reset_for_tests()
    ids: list[int] = []
    barrier = threading.Barrier(8)

    def worker() -> None:
        barrier.wait()
        ids.append(id(Logger.get_instance()))

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert len(set(ids)) == 1, f"Expected one Logger instance, got: {set(ids)}"
    assert Logger() is Logger.get_instance()
    Logger.reset_for_tests()


def test_announcement_factory_creates_correct_types() -> None:
    created_at = datetime.now(timezone.utc)
    exam = AnnouncementFactory.create(
        "exam",
        id="t-exam",
        title="Test Exam",
        content="Body",
        created_at=created_at,
        exam_date=date(2026, 1, 1),
        course_code="BIL3204",
        room="A1",
    )
    assert isinstance(exam, ExamAnnouncement)
    assert exam.announcement_type == "exam"
    assert exam.course_code == "BIL3204"


def test_notification_factory_creates_correct_types() -> None:
    assert isinstance(
        NotificationFactory.create(NotificationChannel.EMAIL), EmailNotification
    )
    assert isinstance(
        NotificationFactory.create("sms"), SMSNotification
    )
    assert isinstance(
        NotificationFactory.create("push"), PushNotification
    )


def test_observer_notifies_subscribers() -> None:
    notifications: list[str] = []
    publisher = AnnouncementPublisher()

    student = Student(
        id="obs-stu",
        name="Test Student",
        email="student@test.edu",
        student_id="S1",
        department="CS",
    )
    teacher = Teacher(
        id="obs-tch",
        name="Test Teacher",
        email="teacher@test.edu",
        employee_id="T1",
        title="Prof",
    )

    publisher.subscribe(
        StudentObserver(
            student=student,
            on_notify=lambda _s, a: notifications.append(f"student:{a.id}"),
        )
    )
    publisher.subscribe(
        TeacherObserver(
            teacher=teacher,
            on_notify=lambda _t, a: notifications.append(f"teacher:{a.id}"),
        )
    )

    announcement = AnnouncementFactory.create(
        "exam",
        id="obs-ann",
        title="Observer Test",
        content="Ping",
        created_at=datetime.now(timezone.utc),
        exam_date=date(2026, 2, 1),
        course_code="TEST",
        room="B2",
    )
    publisher.publish(announcement)

    assert notifications == ["student:obs-ann", "teacher:obs-ann"]


def run_all() -> None:
    tests = [
        test_singleton_logger_single_instance,
        test_announcement_factory_creates_correct_types,
        test_notification_factory_creates_correct_types,
        test_observer_notifies_subscribers,
    ]
    passed = 0
    for test in tests:
        test()
        print(f"PASS  {test.__name__}")
        passed += 1
    print(f"\n{passed}/{len(tests)} pattern verification tests passed.")


if __name__ == "__main__":
    run_all()
