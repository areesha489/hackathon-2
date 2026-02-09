# Phase 1: Data Model & Schema Design

**Date**: 2026-01-08 | **Feature**: Phase II (002-phase-2-web) | **Status**: Complete

---

## Entity-Relationship Diagram

```
┌──────────────────┐          ┌──────────────────┐
│      User        │          │      Task        │
├──────────────────┤          ├──────────────────┤
│ id (PK)          │◄─────────│ id (PK)          │
│ email (UNIQUE)   │  1:N     │ user_id (FK)     │
│ password_hash    │          │ title            │
│ role             │          │ description      │
│ created_at       │          │ completed        │
│                  │          │ created_at       │
│                  │          │ updated_at       │
└──────────────────┘          └──────────────────┘
```

**Relationship**: 1 User → Many Tasks (cascade delete)

---

## User Entity

### Definition
Represents a registered user account in the system.

### Fields

| Field | Type | Constraints | Purpose |
|-------|------|-----------|---------|
| `id` | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique identifier |
| `email` | VARCHAR(255) | UNIQUE, NOT NULL, INDEX | Login credential + unique identifier |
| `password_hash` | VARCHAR(255) | NOT NULL | Hashed password (bcrypt) |
| `role` | ENUM('user', 'admin') | NOT NULL, DEFAULT 'user' | Role-based access control |
| `created_at` | TIMESTAMP | NOT NULL, DEFAULT NOW() | Account creation time |

### Validation Rules

**Email**:
- Format: Valid email (RFC 5322)
- Uniqueness: No duplicate emails in system
- Min length: 5 characters
- Max length: 255 characters

**Password** (during registration/reset):
- Min length: 8 characters
- Must contain: uppercase + lowercase + digit
- Hashing: bcrypt (salt rounds 12)
- Storage: Never store plaintext; only hash

**Role**:
- Valid values: `user`, `admin`
- Default: `user`
- Cannot be changed by user (admin assignment only)

### Indexes

```sql
CREATE INDEX idx_users_email ON users(email);  -- Fast lookup during login
```

### SQLAlchemy Definition

```python
# backend/models/user.py
from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.USER, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationship
    tasks = relationship("Task", back_populates="owner", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email}, role={self.role})>"
```

### Pydantic Schemas

```python
# backend/schemas/user.py
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from enum import Enum

class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True

class UserAdminView(BaseModel):
    """Admin view with all user details"""
    id: int
    email: str
    role: UserRole
    created_at: datetime
    task_count: int  # Computed field

    class Config:
        from_attributes = True
```

---

## Task Entity

### Definition
Represents a single todo item owned by a user.

### Fields

| Field | Type | Constraints | Purpose |
|-------|------|-----------|---------|
| `id` | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique identifier |
| `user_id` | INTEGER | FOREIGN KEY(users.id), NOT NULL, INDEX | Task owner |
| `title` | VARCHAR(255) | NOT NULL | Task name |
| `description` | VARCHAR(5000) | NULL | Additional details |
| `completed` | BOOLEAN | NOT NULL, DEFAULT FALSE, INDEX | Completion state |
| `created_at` | TIMESTAMP | NOT NULL, DEFAULT NOW() | Task creation time |
| `updated_at` | TIMESTAMP | NOT NULL, DEFAULT NOW() | Last modification time |

### Validation Rules

**Title**:
- Min length: 1 character
- Max length: 255 characters
- Required: yes
- Trimmed: yes (no leading/trailing whitespace)

**Description**:
- Min length: 0 characters
- Max length: 5000 characters
- Required: no
- Type: string

**Completed**:
- Type: boolean
- Default: false
- Valid values: true, false

**user_id**:
- Must reference valid User record
- Cannot be NULL
- Cannot be changed after creation (immutable)

### Indexes

```sql
CREATE INDEX idx_tasks_user_id ON tasks(user_id);          -- Fast user task lookup
CREATE INDEX idx_tasks_completed ON tasks(completed);      -- Fast filter by status
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);  -- Composite for common queries
```

### State Transitions

```
Task Lifecycle:

Created (completed=false)
    ↓
    ├→ Update (title/description/completed)
    │   ↓
    │   └→ Same state or toggled completed
    ↓
Deleted (hard delete)
```

**Allowed Transitions**:
- `completed: false` → `completed: true` (mark as done)
- `completed: true` → `completed: false` (mark as incomplete)
- Any state → Delete (permanent removal)
- Title/Description editable at any state

### SQLAlchemy Definition

```python
# backend/models/task.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from datetime import datetime

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String(5000), nullable=True)
    completed = Column(Boolean, default=False, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationship
    owner = relationship("User", back_populates="tasks")

    # Composite index for common queries
    __table_args__ = (
        Index("idx_tasks_user_completed", user_id, completed),
    )

    def __repr__(self):
        return f"<Task(id={self.id}, user_id={self.user_id}, title={self.title}, completed={self.completed})>"
```

### Pydantic Schemas

```python
# backend/schemas/task.py
from pydantic import BaseModel, Field
from datetime import datetime

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = Field(None, max_length=5000)

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = Field(None, max_length=5000)
    completed: bool | None = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class TaskListResponse(BaseModel):
    """Response for task list endpoint"""
    items: list[TaskResponse]
    count: int
    completed_count: int
    pending_count: int
```

---

## Database Constraints

### Primary Keys
- `users.id`: AUTO_INCREMENT INTEGER
- `tasks.id`: AUTO_INCREMENT INTEGER

### Foreign Keys
- `tasks.user_id` → `users.id` (CASCADE DELETE)
  - **Action**: When user is deleted, all their tasks are deleted
  - **Rationale**: Tasks are owned by users; no orphaned tasks allowed

### Unique Constraints
- `users.email`: UNIQUE (no duplicate accounts)

### Not Null Constraints
- User: email, password_hash, role, created_at
- Task: user_id, title, completed, created_at, updated_at

### Check Constraints (application-level)
- `password_hash`: Not empty
- `title`: Not empty, no leading/trailing whitespace
- `role`: Must be 'user' or 'admin'
- `completed`: Must be true or false

---

## Data Integrity Rules

### User Integrity
1. **Email uniqueness**: No two users can have the same email
2. **Password hashing**: Passwords must be hashed (never stored plaintext)
3. **Role validation**: Role must be 'user' or 'admin'

### Task Integrity
1. **User ownership**: Every task must have a valid user_id
2. **User cascade**: If user is deleted, all their tasks are deleted
3. **Title requirement**: Every task must have a non-empty title
4. **Completion state**: completed field must be boolean (true or false)

### Multi-User Isolation (Application-Level Enforcement)
1. **Query filtering**: All task queries must include `WHERE user_id = current_user_id`
2. **Authorization**: Users cannot modify/delete tasks belonging to other users (403 Forbidden)
3. **Admin bypass**: Admin users can query all users/tasks (with role check in endpoint)

---

## Migration Strategy

### Initial Schema (Alembic)

```sql
-- Migration: 001_create_users_tasks_tables.sql

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(10) NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);

CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description VARCHAR(5000),
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);
```

### Alembic Configuration

```python
# backend/alembic/versions/001_initial_schema.py
from alembic import op
import sqlalchemy as sa

def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('password_hash', sa.String(255), nullable=False),
        sa.Column('role', sa.String(10), nullable=False, server_default='user'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_users_email', 'users', ['email'])

    op.create_table(
        'tasks',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(255), nullable=False),
        sa.Column('description', sa.String(5000), nullable=True),
        sa.Column('completed', sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_tasks_user_id', 'tasks', ['user_id'])
    op.create_index('idx_tasks_completed', 'tasks', ['completed'])
    op.create_index('idx_tasks_user_completed', 'tasks', ['user_id', 'completed'])

def downgrade():
    op.drop_table('tasks')
    op.drop_table('users')
```

---

## Query Patterns

### User Queries

```python
# Get user by email (login)
user = db.query(User).filter(User.email == email).first()

# Get user by ID
user = db.query(User).filter(User.id == user_id).first()

# Get all users (admin only)
users = db.query(User).all()
```

### Task Queries

```python
# Get all tasks for user (user-scoped)
tasks = db.query(Task).filter(Task.user_id == user_id).all()

# Get task by ID for user (ownership check)
task = db.query(Task).filter(
    Task.id == task_id,
    Task.user_id == user_id
).first()

# Get pending tasks for user
pending = db.query(Task).filter(
    Task.user_id == user_id,
    Task.completed == False
).all()

# Get completed tasks for user
completed = db.query(Task).filter(
    Task.user_id == user_id,
    Task.completed == True
).all()

# Get all tasks (admin only)
all_tasks = db.query(Task).all()

# Get tasks for user sorted by created_at
tasks = db.query(Task).filter(
    Task.user_id == user_id
).order_by(Task.created_at.desc()).all()
```

---

## Performance Considerations

### Indexes
- `users.email`: Indexed for fast login lookup
- `tasks.user_id`: Indexed for fast user task retrieval
- `tasks.completed`: Indexed for status filtering
- `tasks(user_id, completed)`: Composite index for combined queries

### Query Optimization
- Always include `user_id` filter in task queries to limit dataset
- Use `.first()` instead of `.all()` when retrieving single item
- Use pagination for large result sets (not in MVP, but noted for Phase III)

### N+1 Problem Prevention
- Use SQLAlchemy `joinedload()` when fetching users with task counts
- Avoid implicit relationship loading in loops

---

## Security Considerations

### Password Storage
- Passwords hashed with bcrypt (12 rounds)
- Never compare plaintext passwords directly
- Use constant-time comparison functions

### User Isolation
- All task queries filtered by user_id at ORM level
- Backend enforces user ownership (not frontend)
- Admin queries explicitly bypass user_id filter

### Foreign Key Constraints
- CASCADE DELETE ensures no orphaned tasks when user is deleted
- Foreign key references prevent invalid user_id values

### Timestamps
- Immutable created_at (set once, never updated)
- Mutable updated_at (reflects last modification)
- Used for audit trails (noted for Phase III)

