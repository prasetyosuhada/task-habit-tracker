import os

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://taskhabit_user:taskhabit123@127.0.0.1:5432/taskhabit"
)

BACKEND_PORT = int(os.getenv("BACKEND_PORT", "8000"))

