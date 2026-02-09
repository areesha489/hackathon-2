from fastapi import APIRouter, Depends, HTTPException, status, Response, Request
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from ...core.database import get_db
from ...services.auth_service import AuthService
from ...schemas.auth import LoginRequest, RegisterRequest
from ...schemas.user import UserResponse
from ...core.security import verify_token
from datetime import timedelta
import json


router = APIRouter()


@router.post("/register", response_model=UserResponse)
async def register(
    user_data: RegisterRequest,
    db: AsyncSession = Depends(get_db)
):
    """Register a new user."""
    auth_service = AuthService(db)
    user = await auth_service.register_user(user_data)

    return UserResponse(
        id=str(user.id),
        email=user.email,
        full_name=user.full_name,
        role=user.role,
        avatar_url=user.avatar_url,
        is_active=user.is_active,
        created_at=user.created_at
    )


@router.post("/login")
async def login(
    login_data: LoginRequest,
    response: Response,
    db: AsyncSession = Depends(get_db)
):
    """Login user and set JWT tokens in HTTP-only cookies."""
    auth_service = AuthService(db)

    user = await auth_service.authenticate_user(login_data.email, login_data.password)
    tokens = await auth_service.create_tokens(user)

    # Set tokens as HTTP-only cookies
    response.set_cookie(
        key="access_token",
        value=tokens.access_token,
        httponly=True,
        secure=False,  # Set to True in production with HTTPS
        samesite="lax",
        max_age=15 * 60  # 15 minutes in seconds
    )

    response.set_cookie(
        key="refresh_token",
        value=tokens.refresh_token,
        httponly=True,
        secure=False,  # Set to True in production with HTTPS
        samesite="lax",
        max_age=7 * 24 * 60 * 60  # 7 days in seconds
    )

    return {"message": "Login successful"}


@router.post("/logout")
async def logout(response: Response):
    """Logout user by clearing JWT tokens from cookies."""
    # Clear the tokens by setting them to empty with past expiry
    response.set_cookie(
        key="access_token",
        value="",
        httponly=True,
        max_age=0,
        expires="Thu, 01 Jan 1970 00:00:00 GMT"
    )

    response.set_cookie(
        key="refresh_token",
        value="",
        httponly=True,
        max_age=0,
        expires="Thu, 01 Jan 1970 00:00:00 GMT"
    )

    return {"message": "Logged out successfully"}


@router.post("/refresh")
async def refresh_token(
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db)
):
    """Refresh access token using refresh token."""
    # Get refresh token from cookies
    refresh_token = request.cookies.get("refresh_token")

    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No refresh token provided"
        )

    try:
        # Verify the refresh token
        payload = verify_token(refresh_token)

        # Get user info and create new tokens
        auth_service = AuthService(db)
        user = await auth_service.get_user_by_email(payload.get("email"))
        tokens = await auth_service.create_tokens(user)

        # Set new access token in cookie
        response.set_cookie(
            key="access_token",
            value=tokens.access_token,
            httponly=True,
            secure=False,  # Set to True in production with HTTPS
            samesite="lax",
            max_age=15 * 60  # 15 minutes in seconds
        )

        return {"message": "Token refreshed successfully"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )