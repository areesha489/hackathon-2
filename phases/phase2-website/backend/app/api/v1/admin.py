from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Request
from ...models.user import User
from ...models.task import Task
from ...schemas.user import UserResponse
from ...schemas.task import TaskResponse
from ...core.database import get_db
from ...utils.deps import require_admin
from sqlalchemy.future import select


router = APIRouter()


@router.get("/users", response_model=list[UserResponse])
async def get_all_users(
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    """Get all users in the system (admin only)."""
    # Admin check is done via require_admin dependency
    await require_admin(request)

    result = await db.execute(select(User))
    users = result.scalars().all()

    return [
        UserResponse(
            id=str(user.id),
            email=user.email,
            full_name=user.full_name,
            role=user.role,
            avatar_url=user.avatar_url,
            is_active=user.is_active,
            created_at=user.created_at
        )
        for user in users
    ]


@router.get("/tasks", response_model=list[TaskResponse])
async def get_all_tasks(
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    """Get all tasks in the system (admin only)."""
    # Admin check is done via require_admin dependency
    await require_admin(request)

    result = await db.execute(select(Task))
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