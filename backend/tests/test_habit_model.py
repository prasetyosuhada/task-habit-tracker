from datetime import datetime, timezone
import unittest
from pydantic import ValidationError

from app.models.habit import FrequencyType, Habit
from app.schemas.habit import HabitCreate, HabitResponse, HabitUpdate


class TestHabitModelAndSchemas(unittest.TestCase):
    def test_habit_model_instantiation(self):
        now = datetime.now(timezone.utc)
        habit = Habit(
            id=1,
            name="Read 20 mins",
            description="Daily reading",
            frequency_type=FrequencyType.DAILY,
            custom_days=None,
            color="#4F46E5",
            created_at=now,
            updated_at=now,
        )
        self.assertEqual(habit.id, 1)
        self.assertEqual(habit.name, "Read 20 mins")
        self.assertEqual(habit.frequency_type, FrequencyType.DAILY)
        self.assertEqual(habit.color, "#4F46E5")

    def test_habit_create_schema_valid_daily_default(self):
        payload = {"name": "  Morning Workout  "}
        schema = HabitCreate(**payload)
        self.assertEqual(schema.name, "Morning Workout")
        self.assertEqual(schema.frequency_type, FrequencyType.DAILY)
        self.assertIsNone(schema.custom_days)
        self.assertIsNone(schema.color)

    def test_habit_create_schema_valid_weekly(self):
        payload = {
            "name": "Weekly Review",
            "frequency_type": "weekly",
            "color": "#10B981",
        }
        schema = HabitCreate(**payload)
        self.assertEqual(schema.name, "Weekly Review")
        self.assertEqual(schema.frequency_type, FrequencyType.WEEKLY)
        self.assertEqual(schema.color, "#10B981")

    def test_habit_create_schema_valid_custom(self):
        payload = {
            "name": "Gym Days",
            "frequency_type": "custom",
            "custom_days": ["monday", "wednesday", "friday"],
            "color": "#EF4444",
        }
        schema = HabitCreate(**payload)
        self.assertEqual(schema.name, "Gym Days")
        self.assertEqual(schema.frequency_type, FrequencyType.CUSTOM)
        self.assertEqual(schema.custom_days, ["monday", "wednesday", "friday"])

    def test_habit_create_schema_custom_missing_days_fails(self):
        with self.assertRaises(ValidationError) as cm:
            HabitCreate(name="Gym Days", frequency_type=FrequencyType.CUSTOM, custom_days=None)
        self.assertIn("custom_days is required", str(cm.exception))

    def test_habit_create_schema_empty_name_fails(self):
        with self.assertRaises(ValidationError) as cm:
            HabitCreate(name="   ")
        self.assertIn("Name must not be empty", str(cm.exception))

    def test_habit_create_schema_invalid_frequency_fails(self):
        with self.assertRaises(ValidationError):
            HabitCreate(name="Read", frequency_type="yearly")

    def test_habit_update_schema_partial(self):
        update_schema = HabitUpdate(name="  Read 30 mins  ", color="#3B82F6")
        self.assertEqual(update_schema.name, "Read 30 mins")
        self.assertEqual(update_schema.color, "#3B82F6")
        self.assertIsNone(update_schema.frequency_type)

    def test_habit_update_schema_custom_without_days_fails(self):
        with self.assertRaises(ValidationError):
            HabitUpdate(frequency_type=FrequencyType.CUSTOM, custom_days=None)

    def test_habit_response_schema_from_attributes(self):
        now = datetime.now(timezone.utc)
        habit_orm = Habit(
            id=5,
            name="Meditation",
            description="10 mins daily",
            frequency_type=FrequencyType.DAILY,
            custom_days=None,
            color="#8B5CF6",
            created_at=now,
            updated_at=now,
        )
        response = HabitResponse.model_validate(habit_orm)
        self.assertEqual(response.id, 5)
        self.assertEqual(response.name, "Meditation")
        self.assertEqual(response.frequency_type, FrequencyType.DAILY)
        self.assertEqual(response.color, "#8B5CF6")
        self.assertEqual(response.created_at, now)


if __name__ == "__main__":
    unittest.main(exit=False)

