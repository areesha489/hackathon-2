# Implementation Plan: Phase II — Full-Stack Multi-User Todo Web App

**Branch**: `002-phase-2-web` | **Date**: 2026-01-08 | **Spec**: `specs/002-phase-2-web/spec.md`
**Input**: Production-grade full-stack todo platform with cookie-based authentication, role-based access, and rich task management

## Summary

Transform Phase I CLI app into a production-ready **full-stack web platform** with secure authentication (JWT + HTTP-only cookies), multi-user task isolation, and role-based access (User/Admin). Architecture enforces clean frontend/backend separation (Next.js + FastAPI) communicating exclusively via REST APIs. All data persists in PostgreSQL with user ownership enforced at query level.

---

## Technical Context

**Language/Version**:
- Frontend: TypeScript + Node.js 20+
- Backend: Python 3.11+

**Primary Dependencies**:
- Frontend: Next.js (App Router), React, TailwindCSS, Axios
- Backend: FastAPI, SQLAlchemy, Pydantic, python-jose (JWT)

**Storage**: PostgreSQL (Neon or self-hosted) with SQLAlchemy ORM

**Testing**:
- Frontend: Jest + React Testing Library
- Backend: pytest + httpx (FastAPI test client)

**Target Platform**: Web (Linux/macOS servers for backend; all modern browsers for frontend)

**Project Type**: Web (frontend + backend separation required)

**Performance Goals**:
- API response time: p95 < 500ms (from spec SC-006)
- Concurrent users: 100+ simultaneous sessions
- Task CRUD operations: < 500ms latency

**Constraints**:
- Frontend and backend MUST remain isolated (no shared runtime code)
- All inter-service communication via HTTP REST APIs
- No direct database access from frontend
- User ownership enforced at query level in backend
- JWT tokens never stored in localStorage (HTTP-only cookies only)

**Scale/Scope**:
- Multi-user SaaS platform (100+ concurrent users per instance)
- 2 main roles: User + Admin
- 5 main pages: login, register, dashboard, tasks, profile, admin
- 10+ API endpoints (auth, tasks, admin)

---

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Spec-First Development Compliance
- [x] All feature requirements clearly specified in spec.md (22 functional requirements + 4 user stories)
- [x] Design approach aligns with spec (JWT + HTTP-only cookies, user-scoped queries, 403/404 enforcement)
- [x] Implementation plan references specific spec sections (FR-001 through FR-022, SC-001 through SC-006)

### Deterministic & Reproducible Behavior
- [x] Architecture supports consistent behavior (database-backed state, JWT signature verification)
- [x] State management designed for predictability (AuthContext + backend session enforcement)
- [x] External dependencies managed (PostgreSQL for persistence, JWT for auth)

### Clear Separation of Concerns
- [x] Component boundaries well-defined (frontend/backend isolation, API contracts)
- [x] Module dependencies minimal (frontend calls backend only via HTTP)
- [x] Cross-cutting concerns isolated (auth middleware on both frontend + backend)

### Quality Standards
- [x] Code quality measures planned (TypeScript strict mode, Python type hints, linting via ESLint/Ruff)
- [x] Error handling strategy defined (HTTP status codes from spec, UI error display)
- [x] Testing approach covers quality requirements (contract tests, integration tests, UI E2E tests)

---

## Project Structure

### Documentation (this feature)

```text
specs/002-phase-2-web/
├── spec.md                  # Feature specification (✅ complete)
├── plan.md                  # This file (implementation architecture)
├── research.md              # Phase 0 research (to be created: JWT patterns, auth best practices)
├── data-model.md            # Phase 1: Database schema + entity definitions
├── contracts/               # Phase 1: API contract specifications
├── quickstart.md            # Phase 1: Local setup guide
└── checklists/requirements.md # Quality checklist (✅ passed)
```

### Source Code (repository phases structure)

```text
phases/phase-2-web/
│
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI app instance + middleware setup
│   │   ├── middleware.py    # JWT verification, CORS, error handling
│   │   └── dependencies.py  # Dependency injection (get_current_user, etc.)
│   │
│   ├── api/
│   │   ├── v1/
│   │   │   ├── endpoints/
│   │   │   │   ├── auth.py  # POST /register, /login, /logout, /refresh
│   │   │   │   ├── tasks.py # GET /tasks, POST /tasks, PUT /tasks/{id}, DELETE /tasks/{id}
│   │   │   │   └── admin.py # GET /users, GET /all-tasks (admin only)
│   │   │   └── __init__.py
│   │   └── __init__.py
│   │
│   ├── models/
│   │   ├── user.py          # User model (id, email, password_hash, role, created_at)
│   │   ├── task.py          # Task model (id, user_id, title, description, completed, created_at, updated_at)
│   │   └── __init__.py
│   │
│   ├── schemas/
│   │   ├── user.py          # Pydantic schemas: UserCreate, UserResponse, UserLogin
│   │   ├── task.py          # Pydantic schemas: TaskCreate, TaskUpdate, TaskResponse
│   │   └── __init__.py
│   │
│   ├── core/
│   │   ├── config.py        # Settings (DATABASE_URL, JWT_SECRET, etc.)
│   │   ├── security.py      # Hash/verify password, create JWT tokens
│   │   └── __init__.py
│   │
│   ├── database.py          # SQLAlchemy session management + Base model
│   ├── requirements.txt      # Python dependencies
│   ├── .env.example         # Environment template
│   ├── main.py              # Entry point (uvicorn run command)
│   └── pytest.ini           # Test configuration
│
├── frontend/                # Next.js application
│   ├── app/
│   │   ├── (auth)/          # Route group: login, register (private)
│   │   │   ├── login/page.tsx
│   │   │   └── register/page.tsx
│   │   │
│   │   ├── (dashboard)/     # Route group: protected routes
│   │   │   ├── layout.tsx   # Main layout (sidebar, topbar)
│   │   │   ├── page.tsx     # Dashboard home
│   │   │   ├── tasks/page.tsx
│   │   │   ├── profile/page.tsx
│   │   │   └── admin/page.tsx (admin only via middleware)
│   │   │
│   │   ├── layout.tsx       # Root layout
│   │   ├── page.tsx         # Landing page (redirect to login/dashboard)
│   │   └── error.tsx        # Error UI
│   │
│   ├── context/
│   │   └── AuthContext.tsx  # Global auth state (user, token, login, logout)
│   │
│   ├── middleware.ts        # Route protection (check auth, redirect unauthorized)
│   │
│   ├── lib/
│   │   ├── api.ts           # Axios client with auth interceptor
│   │   ├── auth.ts          # Auth utilities (login, logout, signup)
│   │   └── types.ts         # TypeScript types (User, Task, etc.)
│   │
│   ├── components/
│   │   ├── Navbar.tsx       # Top navigation
│   │   ├── Sidebar.tsx      # Side navigation
│   │   ├── TaskForm.tsx     # Create/edit task form
│   │   ├── TaskList.tsx     # Display filtered/sorted task list
│   │   ├── LoginForm.tsx    # Login form
│   │   ├── RegisterForm.tsx # Registration form
│   │   └── Profile.tsx      # User profile display
│   │
│   ├── package.json
│   ├── tsconfig.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   ├── .env.local.example
│   └── jest.config.js
│
├── README.md                # Setup + run instructions
└── CLAUDE.md               # Project-level instructions (inherit from root)
```

**Structure Decision**: Web application with full frontend/backend separation. Frontend (Next.js) communicates exclusively with backend (FastAPI) via REST APIs. No shared code at runtime. Each layer independently deployable and scalable.

---

## Architecture Decisions

### 1. Authentication Strategy: JWT + HTTP-Only Cookies
- **Decision**: Use JWT (access token + refresh token) stored in HTTP-only cookies
- **Rationale**:
  - HTTP-only cookies prevent XSS token theft (spec requires secure token storage)
  - Dual tokens allow short-lived access tokens + long-lived refresh tokens
  - Frontend middleware can validate presence without parsing token
- **Alternatives Considered**:
  - localStorage (rejected: vulnerable to XSS)
  - Session-based with server-side store (rejected: adds backend statefulness)

### 2. Frontend/Backend Separation: REST APIs Only
- **Decision**: Next.js frontend calls FastAPI backend exclusively via HTTP REST APIs
- **Rationale**:
  - Clear separation of concerns (frontend UI logic / backend data logic)
  - Independent deployment and scaling
  - Frontend-agnostic backend (could support mobile clients later)
- **Alternatives Considered**:
  - Monolithic approach (rejected: violates spec requirement for phase separation)
  - GraphQL (rejected: overkill for simple CRUD; REST simpler for MVP)

### 3. User Isolation: Database Query Filtering
- **Decision**: All backend queries filter by authenticated user_id at the ORM level
- **Rationale**:
  - Prevents accidental data leakage (filtering is enforced in every query)
  - Supports admin queries (admin role gets extra WHERE clauses)
  - Database constraints (foreign keys) enforce referential integrity
- **Alternatives Considered**:
  - Frontend-only filtering (rejected: users could forge API requests)
  - Row-level security in database (rejected: adds complexity; query filtering sufficient)

### 4. Task Management: Full CRUD with State Tracking
- **Decision**: Tasks support create, read, update, delete + completion toggle
- **Rationale**:
  - Covers all user story acceptance scenarios (FR-009 through FR-015)
  - Completion state persists with timestamps for audit trails
- **Alternatives Considered**:
  - Soft deletes (rejected: spec requires hard delete; no audit requirement)
  - Event sourcing (rejected: overkill for MVP; simple state sufficient)

### 5. Error Handling: HTTP Status Codes + UI Messages
- **Decision**: Backend returns spec-compliant status codes (401, 403, 404, 422, 500); frontend displays clear messages
- **Rationale**:
  - Matches FR-019 through FR-022 requirements
  - Clients (frontend or mobile) can handle errors programmatically via status codes
  - User-facing error messages explain what went wrong
- **Alternatives Considered**:
  - Single error code (rejected: loses semantic information)
  - Custom error codes (rejected: HTTP status codes are industry standard)

---

## Complexity Tracking

No Constitution violations. Architecture aligns with spec requirements and project principles.

| Item | Justification |
|------|---------------|
| Frontend/Backend Separation | Required by spec: "clear frontend/backend separation" + phase-2-web isolation |
| Dual Token Strategy (access + refresh) | Balances security (short-lived access) + UX (long-lived refresh) |
| Query-level user filtering | Enforces data isolation per spec FR-011, FR-014 |

---

## Phase 0: Research

**Goal**: Resolve technical decisions + document best practices

### Research Tasks

1. **JWT Best Practices in Next.js + FastAPI**
   - HTTP-only cookie handling in both frameworks
   - Token refresh flow implementation
   - XSS protection strategies

2. **PostgreSQL + SQLAlchemy Design Patterns**
   - User/Task schema design with relationships
   - Query filtering for multi-tenancy
   - Migration tools (Alembic)

3. **Next.js App Router Route Protection**
   - Middleware for authentication
   - Protected vs. public route patterns
   - Session persistence across page refreshes

4. **FastAPI Dependency Injection for Auth**
   - Current user extraction from JWT
   - Role-based access control patterns
   - CORS + middleware order

**Deliverable**: `research.md` with decisions + rationale for each area

---

## Phase 1: Design & Contracts

**Prerequisites**: research.md complete

### Phase 1a: Data Model

**Deliverable**: `data-model.md` defining:
- User entity (id, email, password_hash, role, created_at)
- Task entity (id, user_id FK, title, description, completed, created_at, updated_at)
- Relationships (1 user → many tasks)
- Validation rules (email format, task title length, etc.)
- State transitions (task completion toggle)

### Phase 1b: API Contracts

**Deliverable**: `/contracts/` directory with OpenAPI-style contracts:

**contracts/auth.json**:
- POST /auth/register (email, password) → User + tokens
- POST /auth/login (email, password) → User + tokens
- POST /auth/logout → 204 No Content
- POST /auth/refresh → new tokens
- GET /auth/me → current User

**contracts/tasks.json**:
- GET /tasks → Task[]
- POST /tasks (title, description) → Task
- PUT /tasks/{id} (title, description, completed) → Task
- DELETE /tasks/{id} → 204 No Content

**contracts/admin.json**:
- GET /users → User[] (admin only)
- GET /all-tasks → Task[] (admin only)

### Phase 1c: Quickstart

**Deliverable**: `quickstart.md` with:
- Local setup (clone, pip install, npm install)
- Environment variables (.env template)
- Database setup (PostgreSQL connection)
- Start backend (uvicorn)
- Start frontend (npm run dev)
- Login/register flow walkthrough

---

## Phase 2: Tasks (Handled by /sp.tasks)

**Note**: Phase 2 is generated by `/sp.tasks` command, not included in this plan.

Will break down implementation into:
- Backend setup + models
- Backend API endpoints
- Frontend components + pages
- Frontend auth context + middleware
- Integration tests
- E2E tests

---

## Implementation Flow (High-Level)

### Sprint 1: Backend Foundation
1. Set up FastAPI project + database models
2. Implement User + Task schema
3. Implement JWT auth (register, login, refresh, logout)
4. Implement task CRUD endpoints (with user filtering)

### Sprint 2: Frontend Foundation
1. Set up Next.js project + AuthContext
2. Implement login/register pages
3. Implement middleware for route protection
4. Implement dashboard layout

### Sprint 3: Task Integration
1. Implement task list page (GET /tasks)
2. Implement task create form (POST /tasks)
3. Implement task edit/delete (PUT, DELETE /tasks/{id})
4. Implement task completion toggle

### Sprint 4: Admin + Polish
1. Implement admin dashboard (list users, all tasks)
2. Add error handling + user feedback
3. Add role-based UI visibility (hide admin features from regular users)
4. End-to-end testing (login → create task → verify isolation)

---

## Testing Strategy

### Backend (pytest)
- **Unit Tests**: User registration validation, JWT token creation, task filtering
- **Integration Tests**: Full auth flow (register → login → task CRUD → logout)
- **API Contract Tests**: Verify endpoints match contracts/*.json specifications

### Frontend (Jest + React Testing Library)
- **Unit Tests**: Auth context, API client interceptors
- **Component Tests**: LoginForm, TaskForm, TaskList components
- **Integration Tests**: Login flow → dashboard loads → tasks display
- **E2E Tests**: Full user journey (register → login → create task → mark complete → logout)

### Manual E2E Verification (per spec SC-001 through SC-006)
- ✓ Registration/login completes in < 3 minutes (SC-001)
- ✓ Cross-user access blocked with 403/404 (SC-002)
- ✓ Data persists after backend restart (SC-003)
- ✓ Multi-user simultaneous task creation works (SC-004)
- ✓ JWT persists across page refresh (SC-005)
- ✓ CRUD operations < 500ms (SC-006)

---

## Success Metrics

- ✅ All 22 functional requirements implemented + tested
- ✅ All 4 user stories independently deployable
- ✅ 100% of acceptance scenarios pass
- ✅ All success criteria (SC-001 through SC-006) verified
- ✅ Zero cross-user data leakage
- ✅ Frontend/backend fully isolated (no shared code)
- ✅ Zero 500 errors in normal operation
- ✅ Clean frontend console (no hydration warnings, no broken imports)

---

## Dependencies & Timeline

**Critical Path**:
1. Phase 0 research → Phase 1 design (contracts, data model) → Phase 2 tasks (sprints)

**External Dependencies**:
- PostgreSQL (self-hosted or Neon)
- Node.js 20+
- Python 3.11+

**Risk Mitigation**:
- Phase 1b contracts drive Phase 2 implementation (no rework on API changes)
- Phase 1c quickstart validated before Phase 2 starts
- Automated tests catch integration issues early

