from datetime import datetime, timedelta, timezone
import unittest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import DATABASE_URL
from app.database import Base, get_db
from app.main import app
from app.models.task import Task, TaskPriority, TaskStatus

engine = create_engine(DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class TestTaskAPI(unittest.TestCase):
    def setUp(self):
        Base.metadata.create_all(bind=engine)
        self.db = TestingSessionLocal()

        def override_get_db():
            try:
                yield self.db
            finally:
                pass

        app.dependency_overrides[get_db] = override_get_db
        self.client = TestClient(app)

        # Clear tasks table before each test
        self.db.query(Task).delete()
        self.db.commit()

    def tearDown(self):
        self.db.query(Task).delete()
        self.db.commit()
        self.db.close()
        app.dependency_overrides.clear()

    def test_list_tasks_empty(self):
        response = self.client.get("/api/tasks")
        self.assertEqual(response.status_code, 200)
        json_data = response.json()
        self.assertEqual(json_data["message"], "Success")
        self.assertEqual(json_data["data"], [])

    def test_list_tasks_filtering(self):
        now = datetime.now(timezone.utc)
        task1 = Task(
            title="Task 1",
            category="Work",
            priority=TaskPriority.HIGH,
            status=TaskStatus.TODO,
            deadline=now + timedelta(days=1),
        )
        task2 = Task(
            title="Task 2",
            category="Personal",
            priority=TaskPriority.LOW,
            status=TaskStatus.DONE,
            deadline=now + timedelta(days=2),
        )
        self.db.add_all([task1, task2])
        self.db.commit()

        # Filter status=todo
        res = self.client.get("/api/tasks?status=todo")
        self.assertEqual(res.status_code, 200)
        data = res.json()["data"]
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "Task 1")

        # Filter category=Personal
        res = self.client.get("/api/tasks?category=Personal")
        self.assertEqual(res.status_code, 200)
        data = res.json()["data"]
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "Task 2")

        # Filter priority=high
        res = self.client.get("/api/tasks?priority=high")
        self.assertEqual(res.status_code, 200)
        data = res.json()["data"]
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "Task 1")

    def test_list_tasks_sorting(self):
        now = datetime.now(timezone.utc)
        t_low = Task(
            title="Low Priority",
            priority=TaskPriority.LOW,
            status=TaskStatus.TODO,
            deadline=now + timedelta(days=5),
        )
        t_high = Task(
            title="High Priority",
            priority=TaskPriority.HIGH,
            status=TaskStatus.TODO,
            deadline=now + timedelta(days=1),
        )
        self.db.add_all([t_low, t_high])
        self.db.commit()

        # Sort priority desc (High -> Low)
        res = self.client.get("/api/tasks?sort=priority&order=desc")
        self.assertEqual(res.status_code, 200)
        data = res.json()["data"]
        self.assertEqual(data[0]["title"], "High Priority")
        self.assertEqual(data[1]["title"], "Low Priority")

        # Sort deadline asc (1 day -> 5 days)
        res = self.client.get("/api/tasks?sort=deadline&order=asc")
        self.assertEqual(res.status_code, 200)
        data = res.json()["data"]
        self.assertEqual(data[0]["title"], "High Priority")
        self.assertEqual(data[1]["title"], "Low Priority")


if __name__ == "__main__":
    unittest.main(exit=False)
