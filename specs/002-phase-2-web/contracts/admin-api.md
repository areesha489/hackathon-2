# Admin API Contract

**Base URL**: `/api/v1/admin`
**Authentication**: All endpoints require valid `access_token` cookie with `role: admin`
**Authorization**: Only admin users can access these endpoints (role-based access control)

---

## GET /users

**Description**: List all users in the system (admin only)

**Authentication**: Required (admin role)

**Query Parameters** (optional):
- `skip`: Offset for pagination (default: 0)
- `limit`: Limit results (default: 10, max: 100)

**Request Example**:
```
GET /api/v1/admin/users?skip=0&limit=10
```

**Response** (200 OK):
```json
{
  "items": [
    {
      "id": 1,
      "email": "user1@example.com",
      "role": "user",
      "created_at": "2026-01-08T10:00:00Z",
      "task_count": 5
    },
    {
      "id": 2,
      "email": "admin@example.com",
      "role": "admin",
      "created_at": "2026-01-01T00:00:00Z",
      "task_count": 0
    }
  ],
  "count": 2,
  "total": 2
}
```

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 403 | User is not admin | `{"error": "Admin access required"}` |
| 400 | Invalid pagination parameters | `{"error": "Invalid limit value"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

**Notes**:
- Includes `task_count` for each user (computed field)
- Pagination supported for scalability
- Only accessible by users with `role: admin`

---

## GET /all-tasks

**Description**: List all tasks in the system across all users (admin only)

**Authentication**: Required (admin role)

**Query Parameters** (optional):
- `user_id`: Filter by specific user (optional)
- `completed`: Filter by completion status (true/false)
- `skip`: Offset for pagination (default: 0)
- `limit`: Limit results (default: 20, max: 100)

**Request Example**:
```
GET /api/v1/admin/all-tasks?user_id=1&completed=false&skip=0&limit=20
```

**Response** (200 OK):
```json
{
  "items": [
    {
      "id": 1,
      "user_id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-01-08T10:00:00Z",
      "updated_at": "2026-01-08T10:00:00Z",
      "owner_email": "user1@example.com"
    },
    {
      "id": 2,
      "user_id": 2,
      "title": "Complete project",
      "description": null,
      "completed": true,
      "created_at": "2026-01-07T15:30:00Z",
      "updated_at": "2026-01-08T09:45:00Z",
      "owner_email": "user2@example.com"
    }
  ],
  "count": 2,
  "total": 50
}
```

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 403 | User is not admin | `{"error": "Admin access required"}` |
| 400 | Invalid filter parameters | `{"error": "Invalid user_id"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

**Notes**:
- Returns tasks from all users (no user_id filtering)
- Includes `owner_email` for context
- Pagination supported for large datasets
- Only accessible by users with `role: admin`

---

## Authorization Enforcement

**Role Check**:
- All admin endpoints require `role: admin` in JWT token claims
- Non-admin users receive 403 Forbidden

**Implementation**:
```python
# In FastAPI dependency
def get_admin(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user

# In endpoint
@router.get("/users")
async def list_users(admin: dict = Depends(get_admin), db: Session = Depends(get_db)):
    # Admin-only endpoint
    ...
```

**Notes**:
- Admin role cannot be self-assigned (server-side only)
- Admin endpoints separated from user endpoints to prevent accidental exposure
- All admin actions logged (noted for Phase III)

