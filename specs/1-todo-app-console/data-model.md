# Data Model: AI-Native Todo Application (Console-Based)

**Feature**: 1-todo-app-console
**Date**: 2025-12-25

## Task Entity

### Attributes
- **id** (integer): Unique identifier for the task
  - Auto-generated using auto-increment strategy
  - Required field
  - Primary identifier

- **title** (string): Task title/description
  - Required field
  - Minimum length: 1 character
  - Maximum length: 255 characters

- **description** (string): Detailed task description
  - Optional field
  - Maximum length: 1000 characters
  - Default: empty string

- **priority** (string): Task priority level
  - Required field
  - Allowed values: "High", "Medium", "Low"
  - Default: "Medium"

- **category** (string): Task category/grouping
  - Optional field
  - Maximum length: 50 characters
  - Default: empty string

- **completed** (boolean): Task completion status
  - Required field
  - Default: false

- **created_date** (string): ISO 8601 formatted timestamp
  - Required field
  - Auto-generated on creation
  - Format: YYYY-MM-DDTHH:MM:SS.ssssss

- **updated_date** (string): ISO 8601 formatted timestamp
  - Required field
  - Auto-generated on creation and updates
  - Format: YYYY-MM-DDTHH:MM:SS.ssssss

### Example JSON Representation
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, fruits",
  "priority": "High",
  "category": "Personal",
  "completed": false,
  "created_date": "2025-12-25T10:30:00.123456",
  "updated_date": "2025-12-25T10:30:00.123456"
}
```

## Task Collection

### Structure
- Array of Task objects stored in JSON file
- File name: `tasks.json`
- Root-level array containing all tasks

### Example JSON File
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs, fruits",
    "priority": "High",
    "category": "Personal",
    "completed": false,
    "created_date": "2025-12-25T10:30:00.123456",
    "updated_date": "2025-12-25T10:30:00.123456"
  },
  {
    "id": 2,
    "title": "Finish project documentation",
    "description": "Complete the user guide and API documentation",
    "priority": "High",
    "category": "Work",
    "completed": true,
    "created_date": "2025-12-25T09:15:00.789012",
    "updated_date": "2025-12-25T11:45:00.345678"
  }
]
```

## Validation Rules

### Task Creation
- Title must be provided and not empty
- Priority must be one of: "High", "Medium", "Low"
- ID is auto-generated and must be unique
- created_date and updated_date are auto-generated

### Task Updates
- ID cannot be changed
- updated_date is updated automatically on any change
- All validation rules from creation apply

## State Transitions

### Completion Status
- Tasks can transition from `completed: false` to `completed: true`
- Tasks can transition from `completed: true` to `completed: false`
- Completion status affects filtering capabilities

## Relationships
- No relationships between tasks (standalone entities)
- All tasks are independent