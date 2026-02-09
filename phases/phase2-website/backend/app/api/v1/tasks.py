from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Request
from uuid import UUID
from ...services.task_service import TaskService
from ...schemas.task import TaskCreate, TaskUpdate, TaskResponse
from ...core.database import get_db


router = APIRouter()


@router.get("/", response_model=list[TaskResponse])
async def get_tasks(
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    """Get all tasks for the current user."""
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    user_id = request.state.user.get("sub")
    task_service = TaskService(db)
    return await task_service.get_tasks_for_user(user_id)


@router.post("/", response_model=TaskResponse)
async def create_task(
    request: Request,
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new task for the current user."""
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    user_id = request.state.user.get("sub")
    task_service = TaskService(db)
    return await task_service.create_task(task_data, user_id)


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    request: Request,
    task_id: str,
    task_data: TaskUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a task if the current user owns it."""
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    user_id = request.state.user.get("sub")
    task_service = TaskService(db)

    # Validate UUID format
    try:
        UUID(task_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    return await task_service.update_task(task_id, task_data, user_id)


@router.delete("/{task_id}")
async def delete_task(
    request: Request,
    task_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Delete a task if the current user owns it."""
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    user_id = request.state.user.get("sub")
    task_service = TaskService(db)

    # Validate UUID format
    try:
        UUID(task_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    success = await task_service.delete_task(task_id, user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or you don't have permission to delete it"
        )

    return {"message": "Task deleted successfully"}