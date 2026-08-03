from fastapi import FastAPI

from app.routers import task_router

app = FastAPI(title="Task & Habit Tracker API", version="0.1.0")

app.include_router(task_router, prefix="/api")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
