# Quickstart Guide: AI-Native Todo Application (Console-Based)

**Feature**: 1-todo-app-console
**Date**: 2025-12-25

## Overview
This guide provides setup instructions and basic usage for the console-based todo application.

## Prerequisites
- Python 3.13 or higher
- pip package manager
- Git (for cloning the repository)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Install Dependencies
```bash
# Using pip
pip install rich

# Or using uv (if available)
uv pip install rich
```

### 3. Run the Application
```bash
# Navigate to the source directory
cd src

# Run the application
python __main__.py
```

## Usage Instructions

### Starting the Application
1. Run the application using the command above
2. The main menu will be displayed automatically
3. Follow the on-screen prompts to navigate

### Main Menu Options
1. **Add Task**: Create a new task with title, description, priority, and category
2. **Update Task**: Modify an existing task's properties
3. **Delete Task**: Remove a task from your list
4. **Mark Task Complete/Incomplete**: Toggle the completion status of a task
5. **Search Tasks**: Find tasks containing a specific keyword
6. **Filter Tasks**: Show tasks matching specific criteria (status, priority, category)
7. **Sort Tasks**: Arrange tasks by title, priority, or date
8. **View All Tasks**: Display all tasks in a formatted table
9. **Exit**: Close the application (data persists automatically)

### Data Persistence
- All tasks are automatically saved to `tasks.json` in the application directory
- Data persists between application runs
- The JSON file is human-readable and can be backed up manually

## Example Workflow
1. Start the application
2. Select "Add Task" to create your first task
3. Enter title, description, priority, and category
4. Return to main menu and select "View All Tasks" to see your task
5. Use "Mark Task Complete" to update its status
6. Exit the application - your task will be saved

## Troubleshooting
- If the application fails to start, ensure Python 3.13+ and rich library are installed
- If tasks aren't saving, check that the application has write permissions to its directory
- If the JSON file becomes corrupted, you may need to delete it (this will remove all tasks)

## Development
For developers wanting to modify the application:
1. The code follows a clean architecture pattern with three layers:
   - `src/models/` - Data models
   - `src/repositories/` - Data persistence
   - `src/services/` - Business logic
   - `src/cli/` - User interface
2. Run tests with: `python -m pytest tests/`
3. Follow the architecture patterns described in the implementation plan