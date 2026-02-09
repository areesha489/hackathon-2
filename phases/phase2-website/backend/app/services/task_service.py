from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from fastapi import HTTPException, status
from uuid import UUID
from ..models.task import Task
from ..models.user import User
from ..schemas.task import TaskCreate, TaskUpdate, TaskResponse


class TaskService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_tasks_for_user(self, user_id: str) -> list[TaskResponse]:
        """Get all tasks for a specific user."""
        result = await self.db.execute(
            select(Task).where(Task.owner_id == UUID(user_id))
        )
        tasks = result.scalars().all()

        return [
            TaskResponse(
                id=str(task.id),
                title=task.title,
                description=task.description,
                category=task.category,
                priority=task.priority,
                completed=task.completed,
                owner_id=str(task.owner_id),
                created_at=task.created_at
            )
            for task in tasks
        ]

    async def create_task(self, task_data: TaskCreate, user_id: str) -> TaskResponse:
        """Create a new task for a user."""
        task = Task(
            title=task_data.title,
            description=task_data.description,
            category=task_data.category,
            priority=task_data.priority,
            completed=task_data.completed,
            owner_id=UUID(user_id)
        )

        self.db.add(task)
        await self.db.commit()
        await self.db.refresh(task)

        return TaskResponse(
            id=str(task.id),
            title=task.title,
            description=task.description,
            category=task.category,
            priority=task.priority,
            completed=task.completed,
            owner_id=str(task.owner_id),
            created_at=task.created_at
        )

    async def update_task(self, task_id: str, task_update: TaskUpdate, user_id: str) -> TaskResponse:
        """Update a task if the user owns it."""
        # First check if the task exists and belongs to the user
        result = await self.db.execute(
            select(Task).where(Task.id == UUID(task_id)).where(Task.owner_id == UUID(user_id))
        )
        task = result.scalar_one_or_none()

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found or you don't have permission to update it"
            )

        # Update fields that are provided
        if task_update.title is not None:
            task.title = task_update.title
        if task_update.description is not None:
            task.description = task_update.description
        if task_update.category is not None:
            task.category = task_update.category
        if task_update.priority is not None:
            task.priority = task_update.priority
        if task_update.completed is not None:
            task.completed = task_update.completed

        await self.db.commit()
        await self.db.refresh(task)

        return TaskResponse(
            id=str(task.id),
            title=task.title,
            description=task.description,
            category=task.category,
            priority=task.priority,
            completed=task.completed,
            owner_id=str(task.owner_id),
            created_at=task.created_at
        )

    async def delete_task(self, task_id: str, user_id: str) -> bool:
        """Delete a task if the user owns it."""
        result = await self.db.execute(
            select(Task).where(Task.id == UUID(task_id)).where(Task.owner_id == UUID(user_id))
        )
        task = result.scalar_one_or_none()

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found or you don't have permission to delete it"
            )

        await self.db.delete(task)
        await self.db.commit()

        return True

    async def get_task_by_id(self, task_id: str, user_id: str) -> TaskResponse:
        """Get a specific task by ID if the user owns it."""
        result = await self.db.execute(
            select(Task).where(Task.id == UUID(task_id)).where(Task.owner_id == UUID(user_id))
        )
        task = result.scalar_one_or_none()

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found or you don't have permission to access it"
            )

        return TaskResponse(
            id=str(task.id),
            title=task.title,
            description=task.description,
            category=task.category,
            priority=task.priority,
            completed=task.completed,
            owner_id=str(task.owner_id),
            created_at=task.created_at
        )

    async def validate_task_ownership(self, task_id: str, user_id: str) -> bool:
        """Validate that a user owns a specific task."""
        result = await self.db.execute(
            select(Task).where(Task.id == UUID(task_id)).where(Task.owner_id == UUID(user_id))
        )
        task = result.scalar_one_or_none()

        return task is not None