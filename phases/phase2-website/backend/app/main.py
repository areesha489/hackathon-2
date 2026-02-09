import subprocess
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from .core.config import settings
from .api.v1.api import api_router
from .middleware.auth import auth_middleware
from .core.logging_config import setup_logging
import traceback
import logging
from .core.database import engine
from sqlalchemy import text


# Set up logging
logger = setup_logging(debug=settings.DEBUG)


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)


# @app.on_event("startup")
# def run_migrations():
#     import os
#     # Get the current working directory (which should be the backend directory)
#     current_dir = os.getcwd()
#     subprocess.run(["alembic", "upgrade", "head"], check=True, cwd=current_dir)

# Add authentication middleware
app.middleware("http")(auth_middleware)

# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    # Default CORS for development
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, specify exact origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Include API router
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API"}


@app.get("/health")
async def health_check():
    # Test database connectivity
    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        db_status = f"error: {str(e)}"

    return {
        "status": "healthy",
        "service": "todo-api",
        "database": db_status
    }


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}\n{traceback.format_exc()}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )