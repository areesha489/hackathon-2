#!/usr/bin/env python3
"""
Script to initialize the database with dummy data.
This script is idempotent and safe to run multiple times.
"""

import asyncio
import sys
import os
import hashlib
from datetime import datetime

# Add the app directory to the path so we can import our models
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.config import settings
from app.core.database import Base
from app.models.user import User, UserRole
from app.models.task import Task
from passlib.context import CryptContext


# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return pwd_context.hash(password)


async def init_db():
    """Initialize the database with dummy data."""
    # Create async engine
    engine = create_async_engine(
        settings.DATABASE_URL,
        echo=False,  # Set to True for SQL query logging
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
        pool_recycle=300,
        pool_timeout=30,
    )

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Create async session
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with async_session() as session:
        # Check if users table is empty
        result = await session.execute(select(User))
        existing_users = result.scalars().all()

        if existing_users:
            print("Database already contains users. Skipping initialization.")
            return

        print("Initializing database with dummy data...")

        # Create admin user
        admin_user = User(
            email="admin@example.com",
            password_hash=hash_password("admin123"),
            full_name="Admin User",
            role=UserRole.admin,
            is_active=True
        )

        # Create regular user
        regular_user = User(
            email="user@example.com",
            password_hash=hash_password("user123"),
            full_name="Regular User",
            role=UserRole.user,
            is_active=True
        )

        # Add users to session
        session.add(admin_user)
        session.add(regular_user)
        await session.flush()  # This ensures the IDs are generated

        # Create sample tasks for the regular user
        sample_tasks = [
            Task(
                title="Complete project proposal",
                description="Finish writing the project proposal document and submit for review.",
                category="work",
                priority="high",
                completed=False,
                owner_id=regular_user.id
            ),
            Task(
                title="Buy groceries",
                description="Get milk, bread, eggs, and fruits from the supermarket.",
                category="personal",
                priority="medium",
                completed=False,
                owner_id=regular_user.id
            ),
            Task(
                title="Schedule dentist appointment",
                description="Call the dental clinic to schedule a checkup.",
                category="health",
                priority="low",
                completed=True,
                owner_id=regular_user.id
            )
        ]

        # Add tasks to session
        for task in sample_tasks:
            session.add(task)

        # Commit all changes
        await session.commit()
        print("Database initialized successfully!")
        print(f"Created 1 admin user: admin@example.com")
        print(f"Created 1 regular user: user@example.com")
        print(f"Created 3 tasks for the regular user")


async def test_connection():
    """Test database connection."""
    try:
        engine = create_async_engine(settings.DATABASE_URL)
        async with engine.begin() as conn:
            await conn.execute("SELECT 1")
        print("Database connection successful!")
        return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False


if __name__ == "__main__":
    print("Testing database connection...")
    if not asyncio.run(test_connection()):
        print("Exiting due to database connection failure.")
        sys.exit(1)

    print("Starting database initialization...")
    asyncio.run(init_db())