from typing import Any, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.task import TaskPriority, TaskStatus
from app.schemas.task import TaskResponse
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("", response_model=dict[str, Any])
def list_tasks(
    status: Optional[TaskStatus] = Query(None, description="Filter berdasarkan status task"),
    category: Optional[str] = Query(None, description="Filter berdasarkan kategori task"),
    priority: Optional[TaskPriority] = Query(None, description="Filter berdasarkan prioritas task"),
    sort: Optional[str] = Query(None, description="Urutkan berdasarkan 'deadline' atau 'priority'"),
    order: Optional[str] = Query("asc", description="Arah pengurutan: 'asc' atau 'desc'"),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    tasks = TaskService.get_tasks(
        db=db,
        status=status,
        category=category,
        priority=priority,
        sort=sort,
        order=order,
    )
    # Convert ORM instances to Pydantic TaskResponse dicts
    task_list = [TaskResponse.model_validate(task).model_dump(mode="json") for task in tasks]

    return {
        "data": task_list,
        "message": "Success",
    }
