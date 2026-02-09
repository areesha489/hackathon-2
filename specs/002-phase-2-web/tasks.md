# Tasks: Phase II — Full-Stack Multi-User Todo Web App

**Input**: Design documents from `specs/002-phase-2-web/` (spec.md, plan.md, research.md, data-model.md, contracts/)
**Prerequisites**: ✅ Complete (plan.md, spec.md, research.md, data-model.md, contracts/)

**Tests**: Not included in spec (optional). This task list focuses on implementation only.

**Organization**: Tasks grouped by user story to enable independent implementation and testing of each story.

**Status**: Ready for Phase II implementation (4 user stories, 4 sprints, ~90 tasks total)

---

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

**Dependencies**: None - can start immediately

- [x] T001 Create backend project structure per plan.md in `phases/phase-2-web/backend/`
- [x] T002 Create frontend project structure per plan.md in `phases/phase-2-web/frontend/`
- [x] T003 [P] Initialize Python 3.11+ virtual environment in `phases/phase-2-web/backend/`
- [x] T004 [P] Initialize Node.js 20+ project in `phases/phase-2-web/frontend/`
- [x] T005 [P] Install backend dependencies (FastAPI, SQLAlchemy, Pydantic, python-jose, bcrypt, psycopg2-binary, pytest, httpx) in `phases/phase-2-web/backend/requirements.txt`
- [x] T006 [P] Install frontend dependencies (Next.js, React, TailwindCSS, Axios, Jest, React Testing Library) in `phases/phase-2-web/frontend/package.json`
- [x] T007 [P] Configure backend linting (Ruff) and formatting (Black) in `phases/phase-2-web/backend/pyproject.toml`
- [x] T008 [P] Configure frontend linting (ESLint) and formatting (Prettier) in `phases/phase-2-web/frontend/.eslintrc.json` and `.prettierrc`
- [x] T009 [P] Configure backend TypeScript for Next.js in `phases/phase-2-web/frontend/tsconfig.json`
- [x] T010 [P] Setup Git hooks (pre-commit) for linting in repository root

**Checkpoint**: ✅ Phase 1 Complete - Project structure initialized and dependencies configured

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Database Infrastructure

- [ ] T011 Create PostgreSQL schema migration for User and Task tables in `phases/phase-2-web/backend/alembic/versions/001_initial_schema.py`
- [ ] T012 Create Alembic configuration in `phases/phase-2-web/backend/alembic.ini` and `alembic/env.py`
- [ ] T013 [P] Create SQLAlchemy base model and session management in `phases/phase-2-web/backend/database.py`
- [ ] T014 [P] Create User ORM model per data-model.md in `phases/phase-2-web/backend/models/user.py`
- [ ] T015 [P] Create Task ORM model per data-model.md in `phases/phase-2-web/backend/models/task.py`
- [ ] T016 Create `phases/phase-2-web/backend/models/__init__.py` and export User, Task
- [ ] T017 Setup database environment variables in `phases/phase-2-web/backend/.env.example`

### Backend Core Infrastructure

- [ ] T018 [P] Create FastAPI app initialization in `phases/phase-2-web/backend/app/main.py`
- [ ] T019 [P] Create CORS middleware configuration in `phases/phase-2-web/backend/app/middleware.py`
- [ ] T020 [P] Create global error handler middleware in `phases/phase-2-web/backend/app/middleware.py` (extend if separate file needed)
- [ ] T021 [P] Create JWT security utilities in `phases/phase-2-web/backend/core/security.py` (token creation, verification, password hashing)
- [ ] T022 [P] Create FastAPI dependency injection for authentication in `phases/phase-2-web/backend/app/dependencies.py` (get_current_user, get_admin)
- [ ] T023 Create `phases/phase-2-web/backend/api/v1/__init__.py` and setup API router structure
- [ ] T024 Create Pydantic schemas for User in `phases/phase-2-web/backend/schemas/user.py` (UserCreate, UserLogin, UserResponse)
- [ ] T025 Create Pydantic schemas for Task in `phases/phase-2-web/backend/schemas/task.py` (TaskCreate, TaskUpdate, TaskResponse)
- [ ] T026 Setup environment configuration in `phases/phase-2-web/backend/core/config.py`

### Frontend Core Infrastructure

- [ ] T027 [P] Create Next.js App Router layout in `phases/phase-2-web/frontend/app/layout.tsx`
- [ ] T028 [P] Create landing page redirect in `phases/phase-2-web/frontend/app/page.tsx`
- [ ] T029 [P] Create Next.js middleware for route protection in `phases/phase-2-web/frontend/middleware.ts`
- [ ] T030 [P] Create Axios API client with interceptors in `phases/phase-2-web/frontend/lib/api.ts`
- [ ] T031 [P] Create TypeScript types for User and Task in `phases/phase-2-web/frontend/lib/types.ts`
- [ ] T032 [P] Create AuthContext for global auth state in `phases/phase-2-web/frontend/context/AuthContext.tsx`
- [ ] T033 Setup environment variables in `phases/phase-2-web/frontend/.env.local.example`
- [ ] T034 Configure TailwindCSS in `phases/phase-2-web/frontend/tailwind.config.js`

### Shared Documentation

- [ ] T035 Create backend README in `phases/phase-2-web/backend/README.md` (setup, run, test instructions)
- [ ] T036 Create frontend README in `phases/phase-2-web/frontend/README.md` (setup, run, test instructions)
- [ ] T037 Create `phases/phase-2-web/README.md` (overview, architecture, phase separation)
- [ ] T038 Create `phases/phase-2-web/CLAUDE.md` (project-level instructions inheriting from root)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel ✅

---

## Phase 3: User Story 1 - User Registration and Authentication (Priority: P1) 🎯 MVP

**Goal**: Users can register accounts, log in securely with JWT tokens, and maintain authenticated sessions via HTTP-only cookies.

**Independent Test**: Register new user → login with credentials → verify token in cookie → logout → verify redirect to login

**Acceptance Scenarios**:
1. User registers with email + password → account created
2. User logs in → JWT token returned in cookie
3. Authenticated request with valid token → endpoint accessible
4. Request without/invalid token → 401 Unauthorized
5. Page refresh → JWT token persists, session maintained

### Implementation for User Story 1

#### Backend Auth Endpoints

- [ ] T039 [P] [US1] Create UserService in `phases/phase-2-web/backend/services/user_service.py` (hash password, verify password, get user by email)
- [ ] T040 [US1] Implement POST /auth/register endpoint in `phases/phase-2-web/backend/api/v1/endpoints/auth.py` (validate email, hash password, set cookies)
- [ ] T041 [US1] Implement POST /auth/login endpoint in `phases/phase-2-web/backend/api/v1/endpoints/auth.py` (validate credentials, create tokens, set cookies)
- [ ] T042 [US1] Implement POST /auth/logout endpoint in `phases/phase-2-web/backend/api/v1/endpoints/auth.py` (clear cookies, 204 response)
- [ ] T043 [US1] Implement POST /auth/refresh endpoint in `phases/phase-2-web/backend/api/v1/endpoints/auth.py` (renew access token from refresh cookie)
- [ ] T044 [US1] Implement GET /auth/me endpoint in `phases/phase-2-web/backend/api/v1/endpoints/auth.py` (return current authenticated user)
- [ ] T045 [US1] Add validation for duplicate email registration in UserService (FR-003)
- [ ] T046 [US1] Add password strength validation (min 8 chars, uppercase, lowercase, digit) in UserService
- [ ] T047 [US1] Add error handling and proper HTTP status codes per contracts/auth-api.md

#### Frontend Auth Pages & Components

- [ ] T048 [P] [US1] Create login page in `phases/phase-2-web/frontend/app/(auth)/login/page.tsx`
- [ ] T049 [P] [US1] Create register page in `phases/phase-2-web/frontend/app/(auth)/register/page.tsx`
- [ ] T050 [P] [US1] Create LoginForm component in `phases/phase-2-web/frontend/components/LoginForm.tsx`
- [ ] T051 [P] [US1] Create RegisterForm component in `phases/phase-2-web/frontend/components/RegisterForm.tsx`
- [ ] T052 [US1] Implement form validation (email format, password strength) in components
- [ ] T053 [US1] Integrate AuthContext login/register/logout actions with API calls
- [ ] T054 [US1] Add error handling and user feedback in forms (display error messages)
- [ ] T055 [US1] Implement AuthContext session restoration on page load (call GET /auth/me)

#### Frontend Route Protection

- [ ] T056 [US1] Update middleware.ts to redirect unauthenticated users from /dashboard to /login
- [ ] T057 [US1] Update middleware.ts to redirect authenticated users away from /login and /register to /dashboard
- [ ] T058 [US1] Implement useAuth hook in `phases/phase-2-web/frontend/context/AuthContext.tsx` for easy access to auth state

#### Dashboard Layout (Preparatory)

- [ ] T059 [P] [US1] Create dashboard layout in `phases/phase-2-web/frontend/app/(dashboard)/layout.tsx` (with sidebar, topbar)
- [ ] T060 [P] [US1] Create Navbar component in `phases/phase-2-web/frontend/components/Navbar.tsx` (user avatar, logout button)
- [ ] T061 [P] [US1] Create Sidebar component in `phases/phase-2-web/frontend/components/Sidebar.tsx` (navigation links)

**Checkpoint**: User Story 1 fully functional - users can register, login, logout, and maintain sessions ✅

---

## Phase 4: User Story 2 - Create, View, and Manage Personal Tasks (Priority: P1)

**Goal**: Authenticated users can create, view, update, and delete tasks. User isolation enforced: users can only see/modify their own tasks.

**Independent Test**: Login → create task → verify in list → update task → verify update → delete task → verify gone → verify other user can't see task

**Acceptance Scenarios**:
1. User creates task with title + description → task appears in list
2. User views task list → only their tasks displayed (user-scoped)
3. User attempts to access another user's task via API → 403 Forbidden
4. User updates task → changes persisted and visible
5. User deletes task → task removed from list

### Implementation for User Story 2

#### Backend Task Service & Endpoints

- [ ] T062 [P] [US2] Create TaskService in `phases/phase-2-web/backend/services/task_service.py` (CRUD operations with user_id filtering)
- [ ] T063 [US2] Implement query-level user filtering in TaskService (all queries include `user_id = current_user_id`)
- [ ] T064 [US2] Implement GET /tasks endpoint in `phases/phase-2-web/backend/api/v1/endpoints/tasks.py` (list user's tasks with filtering, sorting)
- [ ] T065 [US2] Implement POST /tasks endpoint in `phases/phase-2-web/backend/api/v1/endpoints/tasks.py` (create new task, set user_id to current user)
- [ ] T066 [US2] Implement PUT /tasks/{id} endpoint in `phases/phase-2-web/backend/api/v1/endpoints/tasks.py` (update task, verify ownership)
- [ ] T067 [US2] Implement DELETE /tasks/{id} endpoint in `phases/phase-2-web/backend/api/v1/endpoints/tasks.py` (delete task, verify ownership)
- [ ] T068 [US2] Add authorization checks (FR-014, FR-015): return 403 Forbidden if user doesn't own task, 404 if not found
- [ ] T069 [US2] Add validation for task fields (title required, max 255 chars; description optional, max 5000 chars)
- [ ] T070 [US2] Add error handling per contracts/tasks-api.md

#### Frontend Task Pages & Components

- [ ] T071 [P] [US2] Create dashboard home page in `phases/phase-2-web/frontend/app/(dashboard)/page.tsx` (redirect to tasks)
- [ ] T072 [P] [US2] Create tasks list page in `phases/phase-2-web/frontend/app/(dashboard)/tasks/page.tsx`
- [ ] T073 [P] [US2] Create TaskList component in `phases/phase-2-web/frontend/components/TaskList.tsx` (display user's tasks)
- [ ] T074 [P] [US2] Create TaskForm component in `phases/phase-2-web/frontend/components/TaskForm.tsx` (create/edit task form)
- [ ] T075 [US2] Implement task creation via TaskForm (POST /tasks, display in list)
- [ ] T076 [US2] Implement task edit via TaskForm modal/inline (PUT /tasks/{id}, update list)
- [ ] T077 [US2] Implement task delete with confirmation (DELETE /tasks/{id}, remove from list)
- [ ] T078 [US2] Add error handling in UI (display 403 Forbidden, 404 Not Found, validation errors)
- [ ] T079 [US2] Implement task list refresh (GET /tasks on page load and after mutations)

**Checkpoint**: User Story 2 fully functional - users can create, view, update, delete tasks with user isolation enforced ✅

---

## Phase 5: User Story 3 - Mark Tasks as Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task completion status. Completion state persists and updates are reflected immediately in UI.

**Independent Test**: Create task → mark complete → verify checkbox/styling → refresh page → verify state persists → toggle incomplete → verify reverts

**Acceptance Scenarios**:
1. User clicks completion checkbox → task marked complete, UI updates immediately
2. User page refreshes → completion state persists correctly
3. User toggles checkbox again → task reverts to incomplete
4. Completed and incomplete tasks visible with distinct styling

### Implementation for User Story 3

#### Backend Completion Endpoint

- [ ] T080 [US3] Add `completed` field update to PUT /tasks/{id} endpoint (from Phase 4 tasks.py)
- [ ] T080a [US3] Ensure completion toggle works via PATCH or PUT with only `completed` field change
- [ ] T081 [US3] Update TaskResponse schema to include `completed` field (should already exist from data-model.md)
- [ ] T082 [US3] Verify `completed` defaults to false for new tasks

#### Frontend Completion UI

- [ ] T083 [P] [US3] Add checkbox to TaskList component in `phases/phase-2-web/frontend/components/TaskList.tsx`
- [ ] T084 [P] [US3] Add CSS styling for completed tasks (strikethrough, different opacity, etc.) in TaskList component
- [ ] T085 [US3] Implement checkbox click handler in TaskList (PATCH/PUT request with `completed: !current`)
- [ ] T086 [US3] Update UI immediately after checkbox click (optimistic update)
- [ ] T087 [US3] Handle API response and update completion state
- [ ] T088 [US3] Add error handling if completion update fails (rollback UI)

**Checkpoint**: User Story 3 fully functional - users can mark tasks complete/incomplete with persistent state ✅

---

## Phase 6: User Story 4 - Logout and Session Management (Priority: P2)

**Goal**: Users can logout securely. After logout, users are redirected to login and cannot access protected routes.

**Independent Test**: Login → verify in dashboard → click logout → verify redirected to login → attempt direct access to dashboard → verify redirected to login

**Acceptance Scenarios**:
1. User clicks logout → redirected to login page
2. User attempts to access dashboard directly → redirected to login
3. Cookie cleared after logout → cannot access protected routes

### Implementation for User Story 4

#### Backend Logout (Already Implemented in US1)

- [ ] T089 [US4] Verify POST /auth/logout endpoint clears both access_token and refresh_token cookies (from Phase 3 T042)
- [ ] T090 [US4] Verify logout response is 204 No Content per contracts/auth-api.md

#### Frontend Logout Handling

- [ ] T091 [P] [US4] Add logout button to Navbar component in `phases/phase-2-web/frontend/components/Navbar.tsx`
- [ ] T092 [US4] Implement logout click handler (call AuthContext.logout, which calls POST /auth/logout)
- [ ] T093 [US4] Implement redirect to /login after logout in middleware or AuthContext
- [ ] T094 [US4] Verify AuthContext clears user state after logout
- [ ] T095 [US4] Test that middleware redirects unauthenticated users from protected routes

#### Session Management Edge Cases

- [ ] T096 [US4] Handle token expiration: if API returns 401, frontend calls refresh endpoint
- [ ] T097 [US4] If refresh also fails, clear session and redirect to login
- [ ] T098 [US4] Test session persistence across page refreshes (useEffect in layout should restore user from /auth/me)

**Checkpoint**: User Story 4 fully functional - users can logout securely, session properly cleared ✅

---

## Phase 7: Admin Features (Priority: P2) - Optional/Future

**Note**: Admin endpoints specified in plan.md and contracts/admin-api.md but not required for MVP (all user stories above are P1 or P2 and primary-value focused).

- [ ] T099 [US-Admin] Implement GET /admin/users endpoint in `phases/phase-2-web/backend/api/v1/endpoints/admin.py` (list all users, admin only)
- [ ] T100 [US-Admin] Implement GET /admin/all-tasks endpoint in `phases/phase-2-web/backend/api/v1/endpoints/admin.py` (list all tasks, admin only)
- [ ] T101 [US-Admin] Create admin dashboard page in `phases/phase-2-web/frontend/app/(dashboard)/admin/page.tsx`
- [ ] T102 [US-Admin] Implement admin UI (show all users, all tasks, filter options)
- [ ] T103 [US-Admin] Update middleware to protect /admin routes (require role: admin)
- [ ] T104 [US-Admin] Hide admin navigation link from non-admin users in Sidebar

**Status**: Defer to Phase III (post-MVP validation)

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements affecting multiple user stories, final validation, documentation

### Testing & Validation

- [ ] T105 [P] Run backend tests: `pytest phases/phase-2-web/backend/tests/ -v`
- [ ] T106 [P] Run frontend tests: `npm run test` in `phases/phase-2-web/frontend/`
- [ ] T107 Run full stack validation per quickstart.md (register → login → create task → mark complete → logout → verify redirect)
- [ ] T108 Test multi-user isolation: Create 2 users, verify user A cannot see user B's tasks
- [ ] T109 Test edge cases:
  - Register with duplicate email → verify error
  - Login with wrong password → verify 401
  - Create task with empty title → verify validation error
  - Access another user's task via direct API call → verify 403
  - Refresh page with active session → verify token persists

### Documentation & Cleanup

- [ ] T110 [P] Update API documentation (OpenAPI/Swagger) from contracts/
- [ ] T111 [P] Update backend README with API endpoint descriptions
- [ ] T112 [P] Update frontend README with component overview
- [ ] T113 [P] Add inline code comments for complex logic (auth flow, user filtering)
- [ ] T114 [P] Remove debug logging and console.log statements
- [ ] T115 Code cleanup and refactoring: remove unused imports, format code per linting rules

### Performance & Security

- [ ] T116 [P] Verify no N+1 query problems in backend (task list, user queries)
- [ ] T117 [P] Verify JWT token expiration and refresh flow works correctly
- [ ] T118 [P] Test password hashing is secure (bcrypt with 12 rounds)
- [ ] T119 [P] Verify CORS configuration doesn't allow unauthorized origins
- [ ] T120 [P] Check for SQL injection vulnerabilities (SQLAlchemy parameterization)
- [ ] T121 [P] Verify environment variables are not committed to git (.env.example only)

### Deployment Preparation

- [ ] T122 [P] Create production .env.example with all required variables
- [ ] T123 [P] Create docker-compose.yml for local PostgreSQL testing (optional)
- [ ] T124 [P] Document deployment steps (backend via Gunicorn, frontend via Vercel/similar)
- [ ] T125 Run quickstart.md validation end-to-end

**Checkpoint**: All user stories complete, tested, documented, ready for deployment ✅

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup)
    ↓ (must complete)
Phase 2 (Foundational)
    ↓ (blocks all user stories)
Phase 3,4,5,6 (User Stories 1-4)
    ↓ (can run in parallel or sequentially)
Phase 7 (Admin - Optional)
    ↓ (can add after MVP)
Phase 8 (Polish)
    ↓ (final phase after all stories)
```

### User Story Dependencies

- **User Story 1 (P1)**: No dependencies on other stories → can proceed independently after Phase 2
- **User Story 2 (P1)**: No dependencies on other stories → can proceed in parallel with US1 after Phase 2
- **User Story 3 (P1)**: No dependencies on other stories → can proceed in parallel with US1/US2 after Phase 2
- **User Story 4 (P2)**: No dependencies on other stories → can proceed in parallel after Phase 2

### Parallel Execution Example (Team of 4)

```
Week 1:
  - All: Complete Phase 1 (Setup) + Phase 2 (Foundational) together

Week 2-3:
  - Developer A: User Story 1 (Auth) - Independent development
  - Developer B: User Story 2 (Task CRUD) - Can work in parallel
  - Developer C: User Story 3 (Completion Toggle) - Can work in parallel
  - Developer D: User Story 4 (Logout) - Can work in parallel

Week 4:
  - All: Phase 8 (Polish, Testing, Documentation)
```

### Sequential Execution (Single Developer)

```
Week 1: Phase 1 + Phase 2 (Setup + Foundational)
Week 2: Phase 3 (User Story 1 - Auth)
Week 3: Phase 4 (User Story 2 - Task CRUD)
Week 4: Phase 5 (User Story 3 - Completion)
Week 5: Phase 6 (User Story 4 - Logout)
Week 6: Phase 8 (Polish + Final Testing)
```

---

## Parallel Opportunities

### Within Phase 1 (Setup)

All [P] tasks can run in parallel:
- T003, T004: Virtual env setup (different languages)
- T005, T006: Dependency installation (different projects)
- T007, T008, T009, T010: Configuration (different files)

### Within Phase 2 (Foundational)

All [P] tasks can run in parallel within their sections:
- Database: T013, T014, T015 (different model files)
- Backend: T018, T019, T020, T021, T022 (different files/middleware)
- Frontend: T027, T028, T029, T030, T031, T032 (different components/files)

### Across User Stories

Once Phase 2 completes:
- Phase 3 (US1 - Auth): Can proceed immediately
- Phase 4 (US2 - Task CRUD): Can start in parallel with Phase 3
- Phase 5 (US3 - Completion): Can start in parallel with Phase 3 & 4
- Phase 6 (US4 - Logout): Can start in parallel with Phase 3, 4, 5

### Within Each User Story

Within US1:
- T039 (backend service) and T048-T051 (frontend components) can run in parallel

Within US2:
- T062 (backend service) and T071-T074 (frontend components) can run in parallel

---

## Implementation Strategy

### Spec-First Development Compliance

1. All tasks reference specific specification requirements (FR-001 through FR-022, SC-001 through SC-006)
2. Implementation must align with:
   - `specs/002-phase-2-web/spec.md` (functional requirements + user stories)
   - `specs/002-phase-2-web/plan.md` (architecture + technology choices)
   - `specs/002-phase-2-web/data-model.md` (database schema + validation)
   - `specs/002-phase-2-web/contracts/` (API request/response contracts)
3. If implementation reveals spec gaps, update spec → then implement (never override spec)

### MVP First (User Stories 1-3 + Core of 4)

**Recommended MVP Scope** (can deploy and demo):

1. ✅ Phase 1: Setup (all tasks)
2. ✅ Phase 2: Foundational (all tasks)
3. ✅ Phase 3: User Story 1 - Auth (all tasks)
4. ✅ Phase 4: User Story 2 - Task CRUD (all tasks)
5. ✅ Phase 5: User Story 3 - Completion (all tasks)
6. ✅ Phase 6: User Story 4 - Logout (all tasks) - COMPLETE FOR MVP
7. ⏸️ Phase 7: Admin Features - **DEFER TO PHASE III**
8. ✅ Phase 8: Polish - Essential parts only (testing, documentation, security)

**MVP Validation Checklist**:

- [ ] Register new user with email + password
- [ ] Login with correct credentials
- [ ] Dashboard loads, empty task list displayed
- [ ] Create task with title + description
- [ ] Task appears in list
- [ ] Update task details
- [ ] Mark task as complete (checkbox works)
- [ ] Unmark task as complete
- [ ] Delete task
- [ ] Logout and verify redirect to login
- [ ] Page refresh maintains session (token persists)
- [ ] Second user cannot see first user's tasks
- [ ] Admin endpoints hidden from non-admin users (middleware works)

### Incremental Delivery Strategy

**Milestone 1: MVP (After Phase 6)**
- Deploy: Auth + Task CRUD + Completion + Logout
- User value: "I can create, track, and manage my tasks securely online"
- Demo: Complete user journey (register → create task → mark complete → logout)

**Milestone 2: Admin Features (After Phase 7)**
- Deploy: Admin dashboard, user management, global task viewing
- User value: "Admins can manage users and view all tasks"

**Milestone 3: Polish & Performance (After Phase 8)**
- Deploy: All tests passing, performance optimized, documentation complete
- User value: "Reliable, fast, well-documented platform"

---

## Task Checklist Format Validation

✅ **Format Compliance Verified**:

All tasks follow the strict format:
```
- [ ] [TaskID] [P?] [Story?] Description with file path
```

Examples:
- ✅ `- [ ] T001 Create backend project structure per plan.md in phases/phase-2-web/backend/`
- ✅ `- [ ] T039 [P] [US1] Create UserService in phases/phase-2-web/backend/services/user_service.py`
- ✅ `- [ ] T105 [P] Run backend tests: pytest phases/phase-2-web/backend/tests/ -v`
- ✅ `- [ ] T083 [P] [US3] Add checkbox to TaskList component in frontend/components/TaskList.tsx`

**Format Components**:
- ✅ Checkbox: All start with `- [ ]`
- ✅ Task ID: Sequential T001-T125
- ✅ [P] marker: Used for parallelizable tasks only
- ✅ [Story] label: Used only for user story phases (T039-T104)
- ✅ Description: Clear action with exact file path
- ✅ File paths: Absolute relative to `phases/phase-2-web/` directory

---

## Notes

- [P] tasks = different files, no dependencies on other incomplete tasks
- [Story] label maps task to user story (US1, US2, US3, US4)
- Each user story should be independently completable and testable
- Commit after each logical task or group of related tasks
- Stop at each checkpoint to validate story independently before proceeding
- Total task count: **125 tasks** (70 Phase 1-2 foundational, 55 user story implementation)
- Estimated implementation time: **4-6 weeks** (1 developer) or **2-3 weeks** (team of 3-4)

---

## Success Criteria (From Specification)

**SC-001**: Users can complete account registration and login in under 3 minutes ✓ (Phase 3)
**SC-002**: All API endpoints enforce user isolation: 100% of cross-user access attempts rejected with 403/404 ✓ (Phase 4)
**SC-003**: Data persists across server restarts: 100% of tasks remain intact ✓ (Phase 2 + PostgreSQL)
**SC-004**: Multi-user isolation proven: User A and B can create tasks without data bleeding ✓ (Phase 4 validation)
**SC-005**: JWT token persists across page refreshes: Users remain authenticated without re-login ✓ (Phase 3 + 6)
**SC-006**: All task CRUD operations succeed within 500ms under normal load ✓ (Phase 8 performance testing)

