"""Task model representing a single todo item."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single todo item with attributes: id, title, description, priority, category, completed status, timestamps."""

    id: int
    title: str
    description: str = ""
    priority: str = "Medium"  # "High", "Medium", "Low"
    category: str = ""
    completed: bool = False
    created_date: str = ""
    updated_date: str = ""

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if not self.title or self.title.strip() == "":
            raise ValueError("Title is required and cannot be empty")

        if self.priority not in ["High", "Medium", "Low"]:
            raise ValueError(f"Priority must be one of: High, Medium, Low. Got: {self.priority}")

        if len(self.title) > 255:
            raise ValueError("Title must be 255 characters or less")

        if len(self.description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        if len(self.category) > 50:
            raise ValueError("Category must be 50 characters or less")

        # Set timestamps if not provided
        if not self.created_date:
            self.created_date = datetime.now().isoformat()

        if not self.updated_date:
            self.updated_date = datetime.now().isoformat()

    def mark_complete(self):
        """Mark the task as complete."""
        self.completed = True
        self.updated_date = datetime.now().isoformat()

    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False
        self.updated_date = datetime.now().isoformat()

    def update(self, **kwargs):
        """Update task attributes."""
        for key, value in kwargs.items():
            if key == "title" and (not value or value.strip() == ""):
                raise ValueError("Title is required and cannot be empty")
            if key == "priority" and value not in ["High", "Medium", "Low"]:
                raise ValueError(f"Priority must be one of: High, Medium, Low. Got: {value}")
            if key == "title" and len(value) > 255:
                raise ValueError("Title must be 255 characters or less")
            if key == "description" and len(value) > 1000:
                raise ValueError("Description must be 1000 characters or less")
            if key == "category" and len(value) > 50:
                raise ValueError("Category must be 50 characters or less")

            if hasattr(self, key):
                setattr(self, key, value)

        self.updated_date = datetime.now().isoformat()

    def to_dict(self):
        """Convert task to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "category": self.category,
            "completed": self.completed,
            "created_date": self.created_date,
            "updated_date": self.updated_date
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Task instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            priority=data.get("priority", "Medium"),
            category=data.get("category", ""),
            completed=data.get("completed", False),
            created_date=data.get("created_date", ""),
            updated_date=data.get("updated_date", "")
        )