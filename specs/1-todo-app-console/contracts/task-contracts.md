# Internal API Contracts: AI-Native Todo Application

**Feature**: 1-todo-app-console
**Date**: 2025-12-25

## Task Repository Interface

### Methods

#### `load_tasks() -> List[Task]`
- **Purpose**: Load all tasks from persistent storage
- **Returns**: List of Task objects
- **Errors**: FileNotAccessibleError, CorruptedDataError
- **Preconditions**: Task file exists or is creatable
- **Postconditions**: Returns all tasks from storage

#### `save_tasks(tasks: List[Task]) -> None`
- **Purpose**: Save all tasks to persistent storage
- **Parameters**: List of Task objects to save
- **Returns**: None
- **Errors**: FileWriteError
- **Preconditions**: Valid list of Task objects provided
- **Postconditions**: Tasks are persisted to storage

#### `get_task_by_id(task_id: int) -> Optional[Task]`
- **Purpose**: Retrieve a specific task by its ID
- **Parameters**: task_id (integer)
- **Returns**: Task object if found, None otherwise
- **Errors**: None
- **Preconditions**: Valid task_id provided
- **Postconditions**: Returns specific task or None

## Task Manager Interface

### Methods

#### `add_task(title: str, description: str, priority: str, category: str) -> Task`
- **Purpose**: Create and add a new task
- **Parameters**:
  - title (required, string)
  - description (optional, string)
  - priority (required, "High"|"Medium"|"Low")
  - category (optional, string)
- **Returns**: Created Task object with assigned ID and timestamps
- **Errors**: ValidationError for invalid inputs
- **Preconditions**: Valid inputs provided
- **Postconditions**: New task added to collection

#### `update_task(task_id: int, **kwargs) -> bool`
- **Purpose**: Update an existing task's properties
- **Parameters**:
  - task_id (integer)
  - kwargs (any task properties to update)
- **Returns**: True if task was found and updated, False otherwise
- **Errors**: ValidationError for invalid inputs
- **Preconditions**: Valid task_id and valid properties to update
- **Postconditions**: Task properties updated, updated_date refreshed

#### `delete_task(task_id: int) -> bool`
- **Purpose**: Remove a task from the collection
- **Parameters**: task_id (integer)
- **Returns**: True if task was found and deleted, False otherwise
- **Errors**: None
- **Preconditions**: Valid task_id provided
- **Postconditions**: Task removed from collection

#### `mark_complete(task_id: int) -> bool`
- **Purpose**: Mark a task as completed
- **Parameters**: task_id (integer)
- **Returns**: True if task was found and updated, False otherwise
- **Errors**: None
- **Preconditions**: Valid task_id provided
- **Postconditions**: Task's completed status set to True

#### `mark_incomplete(task_id: int) -> bool`
- **Purpose**: Mark a task as incomplete
- **Parameters**: task_id (integer)
- **Returns**: True if task was found and updated, False otherwise
- **Errors**: None
- **Preconditions**: Valid task_id provided
- **Postconditions**: Task's completed status set to False

#### `search_tasks(keyword: str) -> List[Task]`
- **Purpose**: Find tasks containing a keyword in title or description
- **Parameters**: keyword (string)
- **Returns**: List of matching Task objects
- **Errors**: None
- **Preconditions**: Valid keyword provided
- **Postconditions**: Returns matching tasks

#### `filter_tasks(status: Optional[bool], priority: Optional[str], category: Optional[str]) -> List[Task]`
- **Purpose**: Filter tasks by various criteria
- **Parameters**:
  - status (optional boolean: completed status)
  - priority (optional string: "High"|"Medium"|"Low")
  - category (optional string)
- **Returns**: List of matching Task objects
- **Errors**: None
- **Preconditions**: Valid filter parameters provided
- **Postconditions**: Returns filtered tasks

#### `sort_tasks(by: str) -> List[Task]`
- **Purpose**: Sort tasks by specified criteria
- **Parameters**: by (string: "title"|"priority"|"due_date"|"created_date")
- **Returns**: List of Task objects sorted by specified criteria
- **Errors**: None
- **Preconditions**: Valid sort criteria provided
- **Postconditions**: Returns sorted tasks