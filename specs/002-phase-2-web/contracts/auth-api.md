# Auth API Contract

**Base URL**: `/api/v1/auth`
**Authentication**: Public endpoints (register, login); Protected endpoints require valid `access_token` cookie

---

## POST /auth/register

**Description**: Register a new user account

**Request**:
```json
{
  "email": "user@example.com",
  "password": "SecurePass123"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "email": "user@example.com",
  "role": "user",
  "created_at": "2026-01-08T12:00:00Z"
}
```

**Cookies Set**:
- `access_token`: JWT token (expires in 30 minutes)
- `refresh_token`: JWT token (expires in 7 days)

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 400 | Invalid email format | `{"error": "Invalid email format"}` |
| 400 | Password too short | `{"error": "Password must be at least 8 characters"}` |
| 422 | Email already registered | `{"error": "Email already registered"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

**Validation Rules**:
- Email: Valid format (RFC 5322), unique across system
- Password: Min 8 chars, must contain uppercase + lowercase + digit

---

## POST /auth/login

**Description**: Authenticate user and retrieve JWT tokens

**Request**:
```json
{
  "email": "user@example.com",
  "password": "SecurePass123"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "email": "user@example.com",
  "role": "user",
  "created_at": "2026-01-08T12:00:00Z"
}
```

**Cookies Set**:
- `access_token`: JWT token (expires in 30 minutes, HttpOnly, Secure, SameSite=Strict)
- `refresh_token`: JWT token (expires in 7 days, HttpOnly, Secure, SameSite=Strict)

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Invalid credentials | `{"error": "Invalid email or password"}` |
| 404 | User not found | `{"error": "User not found"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

---

## POST /auth/logout

**Description**: Clear user session (logout)

**Authentication**: Required (access_token cookie)

**Request**: No body

**Response** (204 No Content):
```
(empty body)
```

**Cookies Cleared**:
- `access_token`: Cleared
- `refresh_token`: Cleared

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

---

## POST /auth/refresh

**Description**: Refresh access token using refresh token

**Authentication**: Required (refresh_token cookie)

**Request**: No body

**Response** (200 OK):
```json
{
  "id": 1,
  "email": "user@example.com",
  "role": "user"
}
```

**Cookies Set**:
- `access_token`: New JWT token (expires in 30 minutes)

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Invalid/expired refresh token | `{"error": "Invalid or expired refresh token"}` |
| 401 | No refresh token provided | `{"error": "Not authenticated"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

---

## GET /auth/me

**Description**: Get current authenticated user

**Authentication**: Required (access_token cookie)

**Request**: No body

**Response** (200 OK):
```json
{
  "id": 1,
  "email": "user@example.com",
  "role": "user",
  "created_at": "2026-01-08T12:00:00Z"
}
```

**Error Responses**:

| Status | Scenario | Response |
|--------|----------|----------|
| 401 | Not authenticated | `{"error": "Not authenticated"}` |
| 401 | Invalid/expired token | `{"error": "Invalid or expired token"}` |
| 500 | Server error | `{"error": "Internal server error"}` |

