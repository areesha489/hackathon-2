from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from typing import Literal


def role_required(allowed_roles: list[str]):
    """Middleware function to check user roles."""
    async def role_check_middleware(request: Request, call_next):
        # Check if user is authenticated (should be done by auth middleware first)
        if not hasattr(request.state, 'user') or request.state.user is None:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"detail": "Not authenticated"}
            )

        user_role = request.state.user.get("role")

        if user_role not in allowed_roles:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content={"detail": "Insufficient permissions"}
            )

        response = await call_next(request)
        return response

    return role_check_middleware


def require_admin(request: Request):
    """Check if user has admin role."""
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    user_role = request.state.user.get("role")
    if user_role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )