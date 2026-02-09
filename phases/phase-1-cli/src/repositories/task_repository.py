"""Task repository for handling JSON-based storage and retrieval."""

import json
import os
from typing import List, Optional
from src.models.task import Task
from src.exceptions import FileNotAccessibleError, CorruptedDataError, FileWriteError


class TaskRepository:
    """Responsible for JSON-based storage and retrieval. Handles reading/writing the task file."""

    def __init__(self, file_path: str = "tasks.json"):
        """Initialize the repository with a file path."""
        self.file_path = file_path

    def load_tasks(self) -> List[Task]:
        """Load all tasks from persistent storage."""
        if not os.path.exists(self.file_path):
            # Create an empty file if it doesn't exist
            self.save_tasks([])
            return []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                if not isinstance(data, list):
                    raise CorruptedDataError(f"Expected a list of tasks in {self.file_path}, got {type(data)}")

                tasks = []
                for item in data:
                    if not isinstance(item, dict):
                        raise CorruptedDataError(f"Expected task to be a dictionary in {self.file_path}")
                    task = Task.from_dict(item)
                    tasks.append(task)
                return tasks
        except json.JSONDecodeError as e:
            raise CorruptedDataError(f"Invalid JSON in {self.file_path}: {str(e)}") from e
        except FileNotFoundError:
            raise FileNotAccessibleError(f"File {self.file_path} not found") from e
        except PermissionError:
            raise FileNotAccessibleError(f"No permission to read {self.file_path}") from e

    def save_tasks(self, tasks: List[Task]) -> None:
        """Save all tasks to persistent storage."""
        try:
            # Convert tasks to dictionaries for JSON serialization
            data = [task.to_dict() for task in tasks]

            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=2, ensure_ascii=False)
        except PermissionError:
            raise FileWriteError(f"No permission to write to {self.file_path}")
        except OSError as e:
            raise FileWriteError(f"Failed to write to {self.file_path}: {str(e)}") from e

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve a specific task by its ID."""
        tasks = self.load_tasks()
        for task in tasks:
            if task.id == task_id:
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """Remove a task from the collection."""
        tasks = self.load_tasks()
        original_length = len(tasks)
        tasks = [task for task in tasks if task.id != task_id]

        if len(tasks) < original_length:
            self.save_tasks(tasks)
            return True
        return False