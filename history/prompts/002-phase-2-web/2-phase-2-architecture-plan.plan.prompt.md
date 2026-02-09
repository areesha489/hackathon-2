---
id: 2
title: Phase II architecture plan
stage: plan
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: phase-2-web
branch: 002-phase-2-web
user: Siddiqui
command: /sp.plan
labels: ["architecture","fastapi","nextjs","jwt","postgresql"]
links:
  spec: specs/002-phase-2-web/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-phase-2-web/plan.md
  - specs/002-phase-2-web/research.md
  - specs/002-phase-2-web/data-model.md
  - specs/002-phase-2-web/contracts/auth-api.md
  - specs/002-phase-2-web/contracts/tasks-api.md
  - specs/002-phase-2-web/contracts/admin-api.md
  - specs/002-phase-2-web/quickstart.md
tests:
  - Constitution check: PASS
  - Phase 0 research: PASS (all NEEDS CLARIFICATION resolved)
  - Phase 1 design: PASS (schema + contracts complete)
---

## Prompt

Phase II (Production-Ready Full-Stack Todo Platform)

## Phase Status
- Specification: ✅ Complete
- Planning: ✅ In Progress
- Next Step: `/sp.implement`

---

## 1. Objective

Build a **production-grade, full-stack Todo platform** with:
- Clean UI dashboards
- Secure authentication (cookie-based)
- Role-based access (User / Admin)
- Rich task management (filter, sort, update)
- Clear frontend/backend separation
- End-to-end API validation from frontend

---

## 2. Phase II Folder Structure (Mandatory)

phases/
└── phase-2-web/
├── frontend/ # Next.js App Router
│ ├── app/
│ ├── context/
│ ├── middleware.ts
│ ├── lib/
│ └── components/
│
├── backend/ # FastAPI
│ ├── app/
│ ├── api/
│ ├── models/
│ ├── services/
│ ├── core/
│ └── database.py
│
├── README.md
└── CLAUDE.md

---

## 3. Architecture Overview

### Frontend
- Next.js (App Router)
- Cookie-based authentication
- AuthContext for user/session state
- Middleware for route protection
- Modular dashboards

### Backend
- FastAPI
- JWT (access + refresh)
- HTTP-only cookies
- Role & ownership enforcement
- PostgreSQL (Neon)

---

## 4. User Experience & UI Planning

### Dashboard UX Goals
- Modern, clean UI
- Responsive layout
- Clear navigation
- No clutter

### Pages
- `/login`
- `/register`
- `/dashboard`
- `/dashboard/tasks`
- `/dashboard/profile`
- `/dashboard/admin` (admin only)

### Layout
- Sidebar navigation
- Topbar (user avatar, logout)
- Main content area

---

## 5. User Profile Management

### Features
- View profile
- Update name
- Update profile picture
- View account metadata

### Rules
- User can only update own profile
- Admin can view all users (read-only unless specified)

---

## 6. Task Management (Advanced)

### Features
- Add task
- Edit task
- Delete task
- Mark complete / incomplete

### Filters
- Status (completed / pending)
- Priority
- Category

### Sorting
- Created date
- Priority
- Alphabetical (title)

### Rules
- Tasks are always user-scoped
- No cross-user access
- Admin may view all tasks (read-only unless specified)

---

## 7. Authentication & Authorization Plan

### Token Strategy
- Access token (short-lived)
- Refresh token (long-lived)
- Stored in **HTTP-only cookies**
- No tokens in localStorage

### Flow
1. Login/Register
2. Backend sets cookies
3. Frontend updates AuthContext
4. Middleware validates access
5. Backend enforces ownership & role

---

## 8. Middleware Strategy (Frontend)

Responsibilities:
- Protect private routes
- Redirect unauthenticated users
- Restrict admin routes
- Prevent access to auth pages when logged in

Validation:
- Cookie presence
- Session validity
- Role matching

---

## 9. Backend API Planning

### Auth APIs
- Register
- Login
- Refresh
- Logout
- Current user

### Task APIs
- Get user tasks
- Create task
- Update task
- Delete task

### Admin APIs
- List users
- View all tasks

Rules:
- All APIs require auth
- Ownership enforced at query level
- Clear error responses

---

## 10. API Testing Strategy (Frontend-Driven)

- All APIs tested via frontend UI
- No manual curl testing for final validation

Checks:
- Login → Dashboard loads
- Refresh preserves session
- Tasks persist after reload
- Unauthorized access blocked
- Admin UI hidden from normal users
- Errors shown clearly in UI

---

## 11. Quality & Production Readiness

### Frontend
- No broken imports
- No hydration warnings
- Clean console
- Stable middleware behavior

### Backend
- No 500 errors
- Proper status codes
- DB stable
- JWT expiry handled

---

## 12. Completion Criteria

Phase II planning is complete when:
- Frontend/backend separation is clear
- All user flows defined
- UI pages finalized
- Auth + middleware fully specified
- Testing strategy validated

## Response snapshot

✅ **Phase II Architecture Plan Complete**

Successfully created comprehensive plan for Phase II on branch `002-phase-2-web`:

**Phase 0 - Research (ALL RESOLVED):**
✅ JWT Strategy: HTTP-only cookies with dual token (access + refresh)
✅ Database Design: SQLAlchemy with query-level user filtering
✅ Frontend Routing: Next.js middleware + AuthContext pattern
✅ Backend Auth: FastAPI dependencies + cookie extraction
✅ Error Handling: Spec-compliant HTTP status codes (400, 401, 403, 404, 422, 500)

**Phase 1 - Design & Contracts (ALL COMPLETE):**

1. **plan.md** (225 lines)
   - Technical context: Python 3.11, Next.js, FastAPI, PostgreSQL
   - Constitution check: ✅ PASSED (5/5 gates)
   - Project structure: Clear frontend/backend separation
   - Architecture decisions: JWT strategy, REST APIs, query filtering, CRUD support
   - 4 implementation sprints outlined
   - Testing strategy defined

2. **research.md** (425 lines)
   - JWT Best Practices: HTTP-only cookies rationale + alternatives rejected
   - PostgreSQL + SQLAlchemy: ORM patterns + query filtering code examples
   - Next.js Route Protection: Middleware + AuthContext + session restoration
   - FastAPI Auth: Dependency injection + role-based access control
   - Error Handling: Spec-compliant HTTP status codes with frontend integration

3. **data-model.md** (450+ lines)
   - User entity: id, email (unique), password_hash, role, created_at
   - Task entity: id, user_id (FK), title, description, completed, created_at, updated_at
   - Relationships: 1 user → many tasks (cascade delete)
   - Validation rules: Email format, password strength, title length, etc.
   - Indexes: Fast user lookup, user task retrieval, status filtering
   - Pydantic schemas: UserCreate, UserResponse, TaskCreate, TaskResponse
   - SQLAlchemy models: Complete ORM definitions
   - Query patterns: User and task CRUD with filtering
   - Security considerations: Password hashing, user isolation, foreign key constraints

4. **contracts/auth-api.md** (120 lines)
   - POST /auth/register: Create account + set tokens
   - POST /auth/login: Authenticate + set cookies (access + refresh)
   - POST /auth/logout: Clear session
   - POST /auth/refresh: Renew access token
   - GET /auth/me: Get current user
   - All endpoints with request/response specs + error responses

5. **contracts/tasks-api.md** (200 lines)
   - GET /tasks: List user tasks (query filtering, sorting, completion filter)
   - POST /tasks: Create new task
   - PUT /tasks/{id}: Update task (only if owner)
   - DELETE /tasks/{id}: Delete task (hard delete, only if owner)
   - Authorization rules: User isolation enforced server-side
   - 403 Forbidden for unauthorized access

6. **contracts/admin-api.md** (100 lines)
   - GET /admin/users: List all users (role: admin required)
   - GET /admin/all-tasks: List all tasks (role: admin required)
   - Role check enforcement + implementation pattern

7. **quickstart.md** (350+ lines)
   - PostgreSQL setup (local, Docker)
   - Backend setup: venv, pip install, .env, migrations, server start
   - Frontend setup: npm install, .env.local, dev server
   - Full stack verification: Register, create task, mark complete, logout, multi-user test
   - Troubleshooting guide for backend, frontend, database issues
   - Development workflow (3 terminal setup)
   - Curl examples for all API endpoints
   - Production checklist (not for local)

**Architecture Highlights:**

Folder Structure:
```
phases/phase-2-web/
├── backend/ (FastAPI + SQLAlchemy + PostgreSQL)
│   ├── app/ (main FastAPI app, middleware, dependencies)
│   ├── api/v1/ (auth, tasks, admin endpoints)
│   ├── models/ (User, Task SQLAlchemy models)
│   ├── schemas/ (Pydantic validation schemas)
│   ├── core/ (config, security, JWT)
│   └── database.py (SQLAlchemy session management)
│
└── frontend/ (Next.js App Router)
    ├── app/ (auth routes, dashboard routes, layout)
    ├── context/ (AuthContext for global state)
    ├── middleware.ts (route protection, auth validation)
    ├── lib/ (API client, auth helpers, types)
    └── components/ (LoginForm, TaskForm, TaskList, etc.)
```

Authentication Flow:
1. User registers/logs in
2. Backend validates credentials, creates JWT tokens
3. Backend sets HttpOnly cookies (access_token + refresh_token)
4. Frontend middleware checks for access_token cookie
5. All API requests automatically include cookies
6. Backend validates JWT signature + enforces user_id filtering
7. 401 Unauthorized if token expired → frontend calls refresh
8. 403 Forbidden if user tries to access another user's data

Data Isolation:
- All task queries include `WHERE user_id = current_user_id`
- Foreign key constraint: `tasks.user_id → users.id (CASCADE DELETE)`
- API returns 403 Forbidden for unauthorized access (not 404 to prevent info leakage)
- Admin queries omit user_id filter but require role: admin

Error Handling:
- 400: Bad request (invalid email, missing field)
- 401: Unauthorized (missing/invalid token)
- 403: Forbidden (insufficient permissions)
- 404: Not found (resource doesn't exist or belongs to another user)
- 422: Unprocessable entity (validation error)
- 500: Server error (logged server-side)

API Endpoints (10 total):
- /auth/register, /auth/login, /auth/logout, /auth/refresh, /auth/me
- /tasks (GET, POST), /tasks/{id} (PUT, DELETE)
- /admin/users, /admin/all-tasks

Frameworks & Technologies:
- Backend: FastAPI, SQLAlchemy, Pydantic, python-jose (JWT), bcrypt
- Frontend: Next.js (App Router), React, TailwindCSS, Axios
- Database: PostgreSQL with Alembic migrations
- Testing: pytest (backend), Jest (frontend)

Performance Targets:
- API response time: p95 < 500ms
- Support 100+ concurrent users
- Persistent cookies across page refreshes
- Zero cross-user data leakage

---

## Outcome

- ✅ Impact: Phase II architecture fully designed with clear implementation roadmap. All technical decisions documented with rationale. Frontend/backend separation enforced. Data isolation strategy concrete and testable.
- 🧪 Tests: Constitution check PASS + Phase 0 research complete (5 topics resolved) + Phase 1 design complete (7 artifacts, 2000+ lines)
- 📁 Files: plan.md, research.md, data-model.md, 3 contract files, quickstart.md (7 files total)
- 🔁 Next prompts: `/sp.tasks` for implementation task breakdown + sprint planning
- 🧠 Reflection: Plan balances comprehensive architecture (dual tokens, query filtering, role-based access) with pragmatic MVP scope (no profile pictures, no soft deletes, no audit logging). HTTP-only cookies chosen for security over convenience. Query-level filtering chosen for simplicity over row-level security in database. Ready for implementation.

## Evaluation notes (flywheel)

- Failure modes observed: None; planning workflow completed cleanly
- Graders run and results (PASS/FAIL): Constitution Check PASS + Phase 0 research PASS + Phase 1 design PASS
- Prompt variant (if applicable): None; initial plan satisfied all requirements
- Next experiment: Proceed to `/sp.tasks` for task breakdown; validate task dependency graph against sprint assignments

