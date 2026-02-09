"""Task manager for handling task operations, validation, filtering, and sorting."""

from datetime import datetime
from typing import List, Optional, Dict, Any
from src.models.task import Task
from src.repositories.task_repository import TaskRepository
from src.utils.validators import (
    validate_priority, validate_title, validate_non_empty_string,
    validate_max_length, validate_task_id, validate_category, validate_description
)


class TaskManager:
    """Implements task management rules and operations. Independent of CLI and persistence format."""

    def __init__(self, repository: TaskRepository):
        """Initialize the task manager with a repository."""
        self.repository = repository

    def add_task(self, title: str, description: str = "", priority: str = "Medium", category: str = "") -> Task:
        """Create and add a new task."""
        # Validate inputs
        validated_title = validate_title(title)
        validated_description = validate_description(description)
        validated_category = validate_category(category)

        if not validate_priority(priority):
            raise ValueError(f"Priority must be one of: High, Medium, Low. Got: {priority}")

        # Load existing tasks to find next ID
        existing_tasks = self.repository.load_tasks()
        next_id = 1
        if existing_tasks:
            next_id = max(task.id for task in existing_tasks) + 1

        # Create new task
        new_task = Task(
            id=next_id,
            title=validated_title,
            description=validated_description,
            priority=priority,
            category=validated_category
        )

        # Add to repository
        existing_tasks.append(new_task)
        self.repository.save_tasks(existing_tasks)

        return new_task

    def update_task(self, task_id: int, **kwargs) -> bool:
        """Update an existing task's properties."""
        validate_task_id(task_id)

        # Validate any provided kwargs
        if 'title' in kwargs:
            kwargs['title'] = validate_title(kwargs['title'])
        if 'description' in kwargs:
            kwargs['description'] = validate_description(kwargs['description'])
        if 'category' in kwargs:
            kwargs['category'] = validate_category(kwargs['category'])
        if 'priority' in kwargs and not validate_priority(kwargs['priority']):
            raise ValueError(f"Priority must be one of: High, Medium, Low. Got: {kwargs['priority']}")

        # Load tasks
        tasks = self.repository.load_tasks()
        task_found = False

        for i, task in enumerate(tasks):
            if task.id == task_id:
                # Update the task
                task.update(**kwargs)
                tasks[i] = task
                task_found = True
                break

        if task_found:
            self.repository.save_tasks(tasks)

        return task_found

    def delete_task(self, task_id: int) -> bool:
        """Remove a task from the collection."""
        validate_task_id(task_id)
        return self.repository.delete_task(task_id)

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as completed."""
        validate_task_id(task_id)

        tasks = self.repository.load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.mark_complete()
                self.repository.save_tasks(tasks)
                return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete."""
        validate_task_id(task_id)

        tasks = self.repository.load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.mark_incomplete()
                self.repository.save_tasks(tasks)
                return True
        return False

    def search_tasks(self, keyword: str) -> List[Task]:
        """Find tasks containing a keyword in title or description."""
        if not keyword:
            return []

        tasks = self.repository.load_tasks()
        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in tasks:
            if (keyword_lower in task.title.lower() or
                keyword_lower in task.description.lower()):
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, status: Optional[bool] = None, priority: Optional[str] = None, category: Optional[str] = None) -> List[Task]:
        """Filter tasks by various criteria."""
        tasks = self.repository.load_tasks()
        filtered_tasks = []

        for task in tasks:
            match = True

            # Check status filter
            if status is not None and task.completed != status:
                match = False

            # Check priority filter
            if match and priority is not None and task.priority != priority:
                match = False

            # Check category filter
            if match and category is not None and task.category.lower() != category.lower():
                match = False

            if match:
                filtered_tasks.append(task)

        return filtered_tasks

    def sort_tasks(self, by: str = "title") -> List[Task]:
        """Sort tasks by specified criteria."""
        tasks = self.repository.load_tasks()

        if by == "title":
            return sorted(tasks, key=lambda t: t.title.lower())
        elif by == "priority":
            # Define priority order: High > Medium > Low
            priority_order = {"High": 1, "Medium": 2, "Low": 3}
            return sorted(tasks, key=lambda t: priority_order.get(t.priority, 4))
        elif by == "created_date":
            return sorted(tasks, key=lambda t: t.created_date)
        elif by == "updated_date":
            return sorted(tasks, key=lambda t: t.updated_date)
        elif by == "due_date":  # Using updated_date as a proxy for due_date since we don't have explicit due dates
            return sorted(tasks, key=lambda t: t.updated_date)
        elif by == "completed":
            return sorted(tasks, key=lambda t: t.completed)  # False (incomplete) first, then True (complete)
        else:
            # Default to title sorting if unknown sort method
            return sorted(tasks, key=lambda t: t.title.lower())

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return self.repository.load_tasks()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID."""
        validate_task_id(task_id)
        return self.repository.get_task_by_id(task_id)