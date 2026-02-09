# Phase I: CLI Todo Application

**Status**: ✅ Complete (Reference Implementation)

---

## Overview

Phase I is the **original CLI-based Todo application** - a fully functional command-line interface for task management with persistence, search, filter, and sorting capabilities.

This phase serves as:
1. Reference implementation for data models and business logic
2. Foundation for Phase II web transformation
3. Historical record of project evolution

---

## Features

### Core Functionality
- ✅ Add tasks with title, description, priority, and category
- ✅ Update existing tasks
- ✅ Delete tasks
- ✅ Mark tasks as complete/incomplete
- ✅ View tasks with detailed information

### Advanced Features
- ✅ Search tasks by keyword
- ✅ Filter by status (complete/pending), priority, category
- ✅ Sort by various criteria (created date, priority, title)
- ✅ Data persistence (JSON-based storage)
- ✅ Menu-driven CLI interface

---

## Project Structure

```
phases/phase-1-cli/
├── src/
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── main.py           # CLI entry point
│   │   ├── menu.py           # Menu interface
│   │   └── commands.py       # CLI command handlers
│   ├── models/
│   │   ├── __init__.py
│   │   ├── task.py           # Task data model
│   │   └── priority.py       # Priority enum
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py   # Business logic
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── task_repository.py # Data persistence
│   ├── utils/
│   │   ├── __init__.py
│   │   └── helpers.py        # Utility functions
│   ├── exceptions.py          # Custom exceptions
│   └── __init__.py
├── requirements.txt
└── README.md
```

---

## Setup & Run

### Prerequisites
- Python 3.8+

### Installation

```bash
cd phases/phase-1-cli

# Create virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### Running

```bash
# From phases/phase-1-cli directory
python -m src.cli.main

# Or directly
python src/cli/main.py
```

---

## Usage

The application presents an interactive menu:

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Search Tasks
6. Filter Tasks
7. Sort Tasks
8. Exit

Enter your choice:
```

### Example Workflow

1. **Add Task**
   - Enter title: "Buy groceries"
   - Enter description: "Milk, eggs, bread"
   - Select priority: 1 (High)
   - Select category: Shopping

2. **View Tasks**
   - Displays all tasks with details

3. **Search Tasks**
   - Search keyword: "groceries"
   - Returns matching tasks

4. **Filter Tasks**
   - Filter by: Status (pending/completed)
   - Filter by: Priority
   - Filter by: Category

5. **Sort Tasks**
   - Sort by: Created date, Priority, Title

---

## Data Model

### Task Entity
- `id`: Unique identifier
- `title`: Task name (required)
- `description`: Additional details (optional)
- `priority`: High/Medium/Low
- `category`: User-defined category
- `completed`: Boolean status
- `created_at`: Creation timestamp
- `updated_at`: Last modification timestamp

---

## Technical Stack

- **Language**: Python 3.8+
- **Data Storage**: JSON file-based persistence
- **Architecture**: Service-Repository pattern
- **CLI**: Click or argparse

---

## Key Classes

### `Task` (models/task.py)
Core data model representing a todo item

### `TaskService` (services/task_service.py)
Business logic for task operations

### `TaskRepository` (repositories/task_repository.py)
Data access layer for persistence

### `TaskMenu` (cli/menu.py)
CLI interface and user interaction

---

## Testing

Run tests (if present):
```bash
pytest tests/ -v
```

---

## Files

- `requirements.txt`: Python dependencies
- `src/`: Source code
- `README.md`: This file

---

## Phase Evolution

**Phase I** → **Phase II**: Web Transformation
- Phase I CLI logic becomes Phase II backend services
- Task model adapted for database persistence
- New authentication layer added
- REST API replaces CLI interface
- Multi-user support with role-based access

---

## Next Phase

For the web-based evolution, see: `phases/phase-2-web/`

---

## Status

✅ **Complete and stable** - Phase I serves as historical reference and foundation for Phase II implementation.

