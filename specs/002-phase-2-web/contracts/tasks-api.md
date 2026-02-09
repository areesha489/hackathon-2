# Tasks API Contract

**Base URL**: `/api/v1/tasks`
**Authentication**: All endpoints require valid `access_token` cookie

---

## GET /tasks

**Description**: List all tasks for the authenticated user

**Authentication**: Required

**Query Parameters** (optional):
- `completed`: Filter by completion status (true/false)
- `sort_by`: Sort field (created_at, title, completed) - default: created_at
- `order`: Sort order (asc, desc) - default: desc

**Request Example**:
```
GET /api/v1/tasks?completed=false&sort_by=created_at&order=desc
```

**Response** (200 OK):
```json
{
  "items": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-01-08T10:00:00Z",
      "updated_at": "2026-01-08T10:00:00Z"
    },
    {
      "id": 2,
      "title": "Complete project",
      "description": null,
      "completed": true,
      "created_at": "2026-01-07T15:30:00Z",
      "updated_at": "2026-01-08T09:45:00Z"
    }
  ],
  "count": 2,
  "completed_count": 1,
  "pending_count": 1
}
```

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 400 | Invalid query parameter | `{"error": "Invalid sort_by value"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

**Notes**:
- Only returns tasks owned by authenticated user (user_id filtering enforced server-side)
- Task list is always user-scoped; users cannot see other users' tasks

---

## POST /tasks

**Description**: Create a new task for the authenticated user

**Authentication**: Required

**Request**:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-01-08T10:00:00Z",
  "updated_at": "2026-01-08T10:00:00Z"
}
```

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 400 | Missing title | `{"error": "Title is required"}` |
| 400 | Title too long | `{"error": "Title must be 255 characters or less"}` |
| 400 | Description too long | `{"error": "Description must be 5000 characters or less"}` |
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 422 | Invalid request format | `{"error": "Invalid request format"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

**Validation**:
- `title`: Required, 1-255 characters
- `description`: Optional, max 5000 characters
- `completed`: Automatically set to false for new tasks

---

## PUT /tasks/{id}

**Description**: Update an existing task (only if owned by authenticated user)

**Authentication**: Required

**Path Parameters**:
- `id`: Task ID (integer)

**Request** (any combination of fields):
```json
{
  "title": "Updated title",
  "description": "Updated description",
  "completed": true
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Updated description",
  "completed": true,
  "created_at": "2026-01-08T10:00:00Z",
  "updated_at": "2026-01-08T11:30:00Z"
}
```

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 400 | Title too long | `{"error": "Title must be 255 characters or less"}` |
| 400 | Description too long | `{"error": "Description must be 5000 characters or less"}` |
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 403 | Task belongs to another user | `{"error": "You do not have permission to update this task"}` |
| 404 | Task not found (or not owned) | `{"error": "Task not found"}` |
| 422 | Invalid request format | `{"error": "Invalid request format"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

**Validation**:
- Task must be owned by authenticated user (enforced server-side)
- All fields optional; only provided fields are updated
- Partial updates supported

**Notes**:
- If task belongs to another user, return 403 Forbidden (not 404, to avoid information leakage)
- `updated_at` timestamp automatically updated by server

---

## DELETE /tasks/{id}

**Description**: Delete an existing task (only if owned by authenticated user)

**Authentication**: Required

**Path Parameters**:
- `id`: Task ID (integer)

**Request**: No body

**Response** (204 No Content):
```
(empty body)
```

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 403 | Task belongs to another user | `{"error": "You do not have permission to delete this task"}` |
| 404 | Task not found (or not owned) | `{"error": "Task not found"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

**Notes**:
- Hard delete (permanent removal, no soft delete)
- Task must be owned by authenticated user (enforced server-side)
- After deletion, task cannot be recovered

---

## Authorization Rules (All Endpoints)

**User Isolation** (Enforced Server-Side):
- Users can only see their own tasks
- Users cannot modify/delete other users' tasks
- 403 Forbidden returned if user attempts unauthorized action
- 404 Not Found returned if task belongs to another user (information protection)

**Query Filtering**:
```python
# All task queries include user_id filter
tasks = db.query(Task).filter(Task.user_id == current_user_id).all()
```

**Admin Access** (Future Enhancement):
- Admins can view all tasks (no user_id filter)
- Implemented via separate `/api/v1/admin/tasks` endpoint (not in MVP)

