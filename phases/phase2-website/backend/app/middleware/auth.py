from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from ..core.security import verify_token
from typing import Dict, Optional


async def auth_middleware(request: Request, call_next):
    """Authentication middleware to protect routes."""
    # Define public routes that don't require authentication
    public_routes = ["/api/v1/auth/login", "/api/v1/auth/register", "/health", "/docs", "/redoc", "/openapi.json"]

    # Check if the current path is a public route
    is_public_route = any(public_route in request.url.path for public_route in public_routes)

    # If it's not a public route, check for authentication
    if not is_public_route and request.url.path.startswith("/api/"):
        access_token = request.cookies.get("access_token")

        if not access_token:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"detail": "Not authenticated"}
            )

        try:
            # Verify the token
            payload = verify_token(access_token)
            # Add user info to request state
            request.state.user = payload
        except Exception as e:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"detail": "Could not validate credentials"}
            )

    response = await call_next(request)
    return response