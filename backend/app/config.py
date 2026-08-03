import os

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/task_habit_db"
)
BACKEND_PORT = int(os.getenv("BACKEND_PORT", "8000"))

