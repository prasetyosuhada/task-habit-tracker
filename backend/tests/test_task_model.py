from datetime import datetime, timezone
import unittest
from pydantic import ValidationError

from app.models.task import Task, TaskPriority, TaskStatus
from app.schemas.task import TaskCreate, TaskResponse, TaskStatusUpdate, TaskUpdate


class TestTaskModelAndSchemas(unittest.TestCase):
    def test_task_model_instantiation(self):
        now = datetime.now(timezone.utc)
        task = Task(
            id=1,
            title="Test Task",
            description="Task description",
            category="Work",
            priority=TaskPriority.HIGH,
            status=TaskStatus.TODO,
            deadline=now,
        )
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Task description")
        self.assertEqual(task.category, "Work")
        self.assertEqual(task.priority, TaskPriority.HIGH)
        self.assertEqual(task.status, TaskStatus.TODO)
        self.assertEqual(task.deadline, now)

    def test_task_create_schema_valid_defaults(self):
        payload = {"title": "  Buy groceries  "}
        schema = TaskCreate(**payload)
        self.assertEqual(schema.title, "Buy groceries")
        self.assertEqual(schema.priority, TaskPriority.MEDIUM)
        self.assertEqual(schema.status, TaskStatus.TODO)
        self.assertIsNone(schema.description)
        self.assertIsNone(schema.category)
        self.assertIsNone(schema.deadline)

    def test_task_create_schema_full_payload(self):
        now = datetime.now(timezone.utc)
        payload = {
            "title": "Complete report",
            "description": "Quarterly financial report",
            "category": "Finance",
            "priority": "high",
            "status": "in_progress",
            "deadline": now.isoformat(),
        }
        schema = TaskCreate(**payload)
        self.assertEqual(schema.title, "Complete report")
        self.assertEqual(schema.description, "Quarterly financial report")
        self.assertEqual(schema.category, "Finance")
        self.assertEqual(schema.priority, TaskPriority.HIGH)
        self.assertEqual(schema.status, TaskStatus.IN_PROGRESS)

    def test_task_create_schema_empty_title_fails(self):
        with self.assertRaises(ValidationError) as cm:
            TaskCreate(title="   ")
        self.assertIn("Title must not be empty", str(cm.exception))

    def test_task_create_schema_invalid_priority_fails(self):
        with self.assertRaises(ValidationError):
            TaskCreate(title="Test", priority="invalid_priority")

    def test_task_create_schema_invalid_status_fails(self):
        with self.assertRaises(ValidationError):
            TaskCreate(title="Test", status="invalid_status")

    def test_task_update_schema_partial(self):
        update_schema = TaskUpdate(title="  New Title  ", status=TaskStatus.DONE)
        self.assertEqual(update_schema.title, "New Title")
        self.assertEqual(update_schema.status, TaskStatus.DONE)
        self.assertIsNone(update_schema.priority)

    def test_task_update_schema_empty_title_fails(self):
        with self.assertRaises(ValidationError):
            TaskUpdate(title="   ")

    def test_task_status_update_schema(self):
        status_schema = TaskStatusUpdate(status=TaskStatus.DONE)
        self.assertEqual(status_schema.status, TaskStatus.DONE)

    def test_task_response_schema_from_attributes(self):
        now = datetime.now(timezone.utc)
        task_orm = Task(
            id=10,
            title="ORM Task",
            description="Desc",
            category="Tech",
            priority=TaskPriority.LOW,
            status=TaskStatus.TODO,
            deadline=now,
            created_at=now,
            updated_at=now,
        )
        response = TaskResponse.model_validate(task_orm)
        self.assertEqual(response.id, 10)
        self.assertEqual(response.title, "ORM Task")
        self.assertEqual(response.priority, TaskPriority.LOW)
        self.assertEqual(response.status, TaskStatus.TODO)
        self.assertEqual(response.created_at, now)
        self.assertEqual(response.updated_at, now)


if __name__ == "__main__":
    unittest.main(exit=False)

