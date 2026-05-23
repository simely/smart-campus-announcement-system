"""
Smart Campus Announcement System — end-to-end demo scenario.

Run from project root:
    PYTHONPATH=. python smart_campus/main.py
"""

from __future__ import annotations

from datetime import date, datetime, timezone

from smart_campus.application.services.campus_service import CampusService
from smart_campus.domain.entities import NotificationChannel, Student, Teacher
from smart_campus.infrastructure.singleton.logger import Logger


def run_smart_campus_scenario() -> None:
    logger = Logger.get_instance()
    campus = CampusService()

    logger.info("=== Smart Campus Scenario Started ===")

    # 1. Create student and teacher
    student = Student(
        id="stu-210601029",
        name="Ayşe Yılmaz",
        email="ayse.yilmaz@smartcampus.edu",
        notification_preferences=[
            NotificationChannel.EMAIL,
            NotificationChannel.PUSH,
        ],
        student_id="210601029",
        department="Bilgisayar Mühendisliği",
    )
    teacher = Teacher(
        id="tch-1042",
        name="Dr. Mehmet Kaya",
        email="mehmet.kaya@smartcampus.edu",
        notification_preferences=[
            NotificationChannel.SMS,
            NotificationChannel.EMAIL,
        ],
        employee_id="T-1042",
        title="Doçent",
    )
    logger.info("Step 1 complete: users created")

    # 2. Notification preferences are set on the entities above
    logger.info(
        "Step 2 complete: student channels=%s teacher channels=%s",
        [channel.value for channel in student.notification_preferences],
        [channel.value for channel in teacher.notification_preferences],
    )

    # 3. Subscribe observers
    campus.register_student(student)
    campus.register_teacher(teacher)
    logger.info(
        "Step 3 complete: %s observer(s) subscribed",
        campus.publisher.subscriber_count,
    )

    # 4–6. Factory creates announcement, publisher broadcasts, observers react
    exam = campus.create_and_publish(
        "exam",
        id="ann-exam-001",
        title="BIL3204 Final Sınavı — Salon Değişikliği",
        content="Final sınavı A-101 salonunda yapılacaktır.",
        created_at=datetime.now(timezone.utc),
        exam_date=date(2026, 6, 15),
        course_code="BIL3204",
        room="A-101",
    )
    logger.info(
        "Steps 4–6 complete: published %s (%s)",
        exam.id,
        exam.summary(),
    )

    # Steps 7–8 run inside observer callbacks:
    # NotificationFactory -> channel notification -> console + Logger

    logger.info("=== Smart Campus Scenario Finished ===")
    print()
    print("Scenario summary:")
    print(f"  • Subscribers : {campus.publisher.subscriber_count}")
    print(f"  • Published   : {exam.title}")
    print(f"  • Student prefs: {[c.value for c in student.notification_preferences]}")
    print(f"  • Teacher prefs: {[c.value for c in teacher.notification_preferences]}")


def main() -> None:
    run_smart_campus_scenario()


if __name__ == "__main__":
    main()
