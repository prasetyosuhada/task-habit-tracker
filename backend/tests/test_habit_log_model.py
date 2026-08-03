from datetime import date, datetime, timezone
import unittest

from app.models.habit import FrequencyType, Habit
from app.models.habit_log import HabitLog
from app.schemas.habit_log import HabitCheckInCreate, HabitLogCreate, HabitLogResponse


class TestHabitLogModelAndSchemas(unittest.TestCase):
    def test_habit_log_model_instantiation(self):
        now = datetime.now(timezone.utc)
        today = date(2026, 7, 25)
        habit = Habit(
            id=1,
            name="Daily Reading",
            frequency_type=FrequencyType.DAILY,
        )
        log = HabitLog(
            id=10,
            habit_id=1,
            date=today,
            completed=True,
            created_at=now,
            habit=habit,
        )
        self.assertEqual(log.id, 10)
        self.assertEqual(log.habit_id, 1)
        self.assertEqual(log.date, today)
        self.assertTrue(log.completed)
        self.assertEqual(log.habit.name, "Daily Reading")

    def test_habit_checkin_create_schema_defaults(self):
        today = date(2026, 7, 25)
        schema = HabitCheckInCreate(date=today)
        self.assertEqual(schema.date, today)
        self.assertTrue(schema.completed)

    def test_habit_checkin_create_schema_explicit(self):
        today = date(2026, 7, 25)
        schema = HabitCheckInCreate(date=today, completed=False)
        self.assertEqual(schema.date, today)
        self.assertFalse(schema.completed)

    def test_habit_log_create_schema(self):
        today = date(2026, 7, 25)
        schema = HabitLogCreate(habit_id=2, date=today, completed=True)
        self.assertEqual(schema.habit_id, 2)
        self.assertEqual(schema.date, today)
        self.assertTrue(schema.completed)

    def test_habit_log_response_schema_from_attributes(self):
        now = datetime.now(timezone.utc)
        today = date(2026, 7, 25)
        log_orm = HabitLog(
            id=100,
            habit_id=5,
            date=today,
            completed=True,
            created_at=now,
        )
        response = HabitLogResponse.model_validate(log_orm)
        self.assertEqual(response.id, 100)
        self.assertEqual(response.habit_id, 5)
        self.assertEqual(response.date, today)
        self.assertTrue(response.completed)
        self.assertEqual(response.created_at, now)


if __name__ == "__main__":
    unittest.main(exit=False)
