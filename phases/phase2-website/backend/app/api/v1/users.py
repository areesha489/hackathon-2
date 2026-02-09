from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Request
from ...services.user_service import UserService
from ...schemas.user import UserUpdate, UserResponse
from ...core.database import get_db


router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    """Get current user's profile."""
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    user_id = request.state.user.get("sub")
    user_service = UserService(db)
    return await user_service.get_current_user(user_id)


@router.put("/me", response_model=UserResponse)
async def update_current_user(
    request: Request,
    user_update: UserUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update current user's profile."""
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    user_id = request.state.user.get("sub")
    user_service = UserService(db)
    return await user_service.update_current_user(user_id, user_update)