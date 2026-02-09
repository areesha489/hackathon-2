from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update
from fastapi import HTTPException, status
from ..models.user import User
from ..schemas.user import UserUpdate, UserResponse


class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_current_user(self, user_id: str) -> UserResponse:
        """Get current user by ID."""
        result = await self.db.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one_or_none()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return UserResponse(
            id=str(user.id),
            email=user.email,
            full_name=user.full_name,
            role=user.role,
            avatar_url=user.avatar_url,
            is_active=user.is_active,
            created_at=user.created_at
        )

    async def update_current_user(self, user_id: str, user_update: UserUpdate) -> UserResponse:
        """Update current user's profile."""
        result = await self.db.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one_or_none()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        # Update fields that are provided
        if user_update.full_name is not None:
            user.full_name = user_update.full_name
        if user_update.avatar_url is not None:
            user.avatar_url = user_update.avatar_url

        await self.db.commit()
        await self.db.refresh(user)

        return UserResponse(
            id=str(user.id),
            email=user.email,
            full_name=user.full_name,
            role=user.role,
            avatar_url=user.avatar_url,
            is_active=user.is_active,
            created_at=user.created_at
        )