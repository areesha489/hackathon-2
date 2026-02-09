# Phase I: CLI Todo Application

**Phase**: 1 (Reference Implementation)
**Status**: ✅ Complete
**Language**: Python 3.8+
**Type**: Console-based Todo Manager

---

## Quick Reference

- **Entry Point**: `src/cli/main.py`
- **Core Logic**: `src/services/task_service.py`
- **Data Model**: `src/models/task.py`
- **Persistence**: `src/repositories/task_repository.py`

---

## Architecture

```
CLI Menu Interface
       ↓
   Commands (CLI Handlers)
       ↓
   Services (Business Logic)
       ↓
   Repositories (Data Access)
       ↓
   JSON File Storage
```

### Key Components

1. **Task Model**
   - Represents todo item with properties
   - Includes validation and serialization

2. **TaskService**
   - Business logic: create, update, delete, search, filter, sort
   - Enforces business rules

3. **TaskRepository**
   - Data access layer
   - Handles JSON persistence
   - File I/O operations

4. **CLI Menu**
   - User interface
   - Command dispatching
   - Input validation

---

## Core Features

### CRUD Operations
- Create: Add new tasks
- Read: View tasks with filtering
- Update: Modify existing tasks
- Delete: Remove tasks

### Advanced Features
- Search by keyword
- Filter by status/priority/category
- Sort by multiple criteria
- Data persistence between sessions

---

## Development

### Running Locally

```bash
cd phases/phase-1-cli
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m src.cli.main
```

### Code Structure

- All code in `src/` directory
- Organized by responsibility (cli, models, services, repositories)
- Each module has clear purpose

---

## Phase I → Phase II Evolution

**What Stays**:
- Task model logic (minimal adaptation needed)
- Business logic patterns (services layer)
- Core algorithms (search, filter, sort)

**What Changes**:
- CLI → REST API
- JSON file → PostgreSQL database
- Single user → Multi-user with auth
- Console → Web UI (Next.js)
- Manual entry → HTTP endpoints

---

## Notes

- Phase I is **stable and complete** for CLI use
- All Phase I features work independently
- Phase II reuses/adapts Phase I patterns
- Historical reference for project evolution

---

## Next Steps

For web-based version: See `phases/phase-2-web/`

