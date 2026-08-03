from typing import Optional, Sequence
from sqlalchemy import case, select
from sqlalchemy.orm import Session

from app.models.task import Task, TaskPriority, TaskStatus


class TaskService:
    @staticmethod
    def get_tasks(
        db: Session,
        status: Optional[TaskStatus] = None,
        category: Optional[str] = None,
        priority: Optional[TaskPriority] = None,
        sort: Optional[str] = None,
        order: Optional[str] = "asc",
    ) -> Sequence[Task]:
        query = select(Task)

        # 1. Apply filters
        if status is not None:
            query = query.where(Task.status == status)

        if category is not None and category.strip():
            query = query.where(Task.category.ilike(f"%{category.strip()}%"))


        if priority is not None:
            query = query.where(Task.priority == priority)

        # 2. Apply sorting
        order_lower = (order or "asc").lower()
        is_desc = order_lower == "desc"

        if sort == "deadline":
            if is_desc:
                query = query.order_by(Task.deadline.desc().nulls_last(), Task.id.desc())
            else:
                query = query.order_by(Task.deadline.asc().nulls_last(), Task.id.asc())

        elif sort == "priority":
            priority_order = case(
                (Task.priority == TaskPriority.HIGH, 3),
                (Task.priority == TaskPriority.MEDIUM, 2),
                (Task.priority == TaskPriority.LOW, 1),
                else_=0,
            )
            if is_desc:
                query = query.order_by(priority_order.desc(), Task.id.desc())
            else:
                query = query.order_by(priority_order.asc(), Task.id.asc())

        else:
            # Default sorting by created_at desc
            query = query.order_by(Task.created_at.desc(), Task.id.desc())

        result = db.scalars(query)
        return result.all()
