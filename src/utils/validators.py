"""Input validation utilities for the todo application."""

from typing import Any, Optional


def validate_priority(priority: str) -> bool:
    """Validate that priority is one of the allowed values."""
    return priority in ["High", "Medium", "Low"]


def validate_non_empty_string(value: str, field_name: str = "Field") -> str:
    """Validate that a string is not empty or just whitespace."""
    if not value or not value.strip():
        raise ValueError(f"{field_name} cannot be empty or just whitespace")
    return value.strip()


def validate_max_length(value: str, max_length: int, field_name: str = "Field") -> str:
    """Validate that a string does not exceed the maximum length."""
    if len(value) > max_length:
        raise ValueError(f"{field_name} cannot exceed {max_length} characters")
    return value


def validate_task_id(task_id: Any) -> int:
    """Validate that a task ID is a positive integer."""
    if not isinstance(task_id, int) or task_id <= 0:
        raise ValueError("Task ID must be a positive integer")
    return task_id


def validate_category(category: str) -> str:
    """Validate category field."""
    if not category:
        return ""
    return validate_max_length(category.strip(), 50, "Category")


def validate_description(description: str) -> str:
    """Validate description field."""
    if not description:
        return ""
    return validate_max_length(description, 1000, "Description")


def validate_title(title: str) -> str:
    """Validate title field."""
    title = validate_non_empty_string(title, "Title")
    return validate_max_length(title, 255, "Title")


def validate_status(status: Optional[bool]) -> Optional[bool]:
    """Validate status parameter."""
    if status is not None and not isinstance(status, bool):
        raise ValueError("Status must be a boolean or None")
    return status