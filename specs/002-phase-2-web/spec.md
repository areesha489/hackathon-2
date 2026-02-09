# Feature Specification: Phase II — Full-Stack Multi-User Todo Web App

**Feature Branch**: `002-phase-2-web`
**Created**: 2026-01-08
**Status**: Draft
**Input**: Repository Re-Organization + Phase II Specification for authenticated, multi-user web application with JWT, REST API, and data persistence

## User Scenarios & Testing *(mandatory)*

<!--
  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.
  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,
  you should still have a viable MVP (Minimum Viable Product) that delivers value.
  
  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.
  Think of each story as a standalone slice of functionality that can be:
  - Developed independently
  - Tested independently
  - Deployed independently
  - Demonstrated to users independently
-->

### User Story 1 - User Registration and Authentication (Priority: P1)

A new user can register an account with the web application by providing an email and password, then log in securely using JWT-based authentication. Once authenticated, the user receives a JWT token that grants access to their personal task data.

**Why this priority**: Authentication is the foundation for all multi-user functionality. Without secure user authentication, the system cannot enforce data isolation and task ownership rules.

**Independent Test**: Can be fully tested by registering a new user account, logging in with correct credentials, verifying JWT token is returned, and confirming subsequent API requests reject invalid/missing tokens. Delivers secure user isolation and authentication foundation.

**Acceptance Scenarios**:

1. **Given** user is on signup page, **When** user enters email and password, **Then** account is created and user can log in with those credentials
2. **Given** user is on login page, **When** user enters correct email and password, **Then** system returns a valid JWT token
3. **Given** user has a JWT token, **When** user includes it in `Authorization: Bearer <token>` header, **Then** API endpoints are accessible
4. **Given** user makes API request without or with invalid token, **When** request is received, **Then** API returns `401 Unauthorized`
5. **Given** user logs out, **When** page is refreshed, **Then** JWT token is retained and user remains logged in (persistence)

---

### User Story 2 - Create, View, and Manage Personal Tasks (Priority: P1)

An authenticated user can add new tasks with a title and optional description, view all their tasks in a list, update task details, and delete tasks. The system ensures users can only see and modify their own tasks.

**Why this priority**: This is the core functionality that transforms the CLI app into a multi-user web service. Without task CRUD operations, the application has no user value.

**Independent Test**: Can be fully tested by creating multiple tasks, viewing the list, editing a task, and deleting a task. Verify that another user account cannot see these tasks. Delivers complete task lifecycle management with enforced data isolation.

**Acceptance Scenarios**:

1. **Given** authenticated user is on task dashboard, **When** user clicks "Add Task", **Then** user can enter title and optional description to create a new task
2. **Given** user has created tasks, **When** user views task list, **Then** all of their tasks are displayed with correct details
3. **Given** user views task list, **When** another user (different account) views their own list, **Then** the first user's tasks are NOT visible to the second user
4. **Given** user has a task, **When** user updates the task title/description, **Then** changes are persisted and visible on next page load
5. **Given** user has a task, **When** user deletes it and views the list, **Then** the task is no longer present
6. **Given** authenticated user has tasks, **When** they attempt to access another user's task via direct API call, **Then** API returns `403 Forbidden`

---

### User Story 3 - Mark Tasks as Complete/Incomplete (Priority: P1)

An authenticated user can mark their tasks as complete or incomplete by toggling a checkbox. The completion status is persisted and reflects the user's task progress.

**Why this priority**: Task completion tracking is essential to the todo app's core value—allowing users to track progress and manage workflow state.

**Independent Test**: Can be fully tested by creating a task, marking it complete, verifying visual state changes, then toggling back to incomplete. Verify completion state persists after page refresh. Delivers task lifecycle state management.

**Acceptance Scenarios**:

1. **Given** user has a task marked incomplete, **When** user clicks the completion checkbox, **Then** task is marked complete and UI updates immediately
2. **Given** user has completed tasks, **When** user exits and returns to app, **Then** completion state is persisted correctly
3. **Given** user has marked task complete, **When** user clicks the checkbox again, **Then** task reverts to incomplete state
4. **Given** completed and incomplete tasks exist, **When** user views the task list, **Then** both statuses are clearly visible with appropriate styling

---

### User Story 4 - Logout and Session Management (Priority: P2)

An authenticated user can log out from the application, which clears their session. After logout, the user is redirected to the login page and cannot access protected routes without re-authenticating.

**Why this priority**: Secure logout and session management are important for security and multi-user scenarios where shared devices may be used. This ensures users don't remain logged in when they don't intend to.

**Independent Test**: Can be fully tested by logging in, clicking logout, verifying redirect to login page, and confirming that attempting to access the dashboard redirects back to login. Delivers secure session management.

**Acceptance Scenarios**:

1. **Given** user is authenticated and viewing their task dashboard, **When** user clicks "Logout", **Then** user is redirected to the login page
2. **Given** user has logged out, **When** user attempts to access the dashboard directly, **Then** they are redirected to the login page
3. **Given** user has logged out, **When** they manually return to a protected route, **Then** they are forced to log in again

---

### Edge Cases

- What happens when a user tries to register with an email that already exists? (Return appropriate error message)
- What happens when JWT token expires? (API returns 401; frontend should redirect to login)
- What happens if a user modifies their browser's JWT token? (Invalid signature; API rejects with 401)
- How does the system handle concurrent requests from the same user? (All requests with valid JWT are processed normally)
- What happens if task data is corrupted or missing from the database? (API returns 500; log error for investigation)


## Requirements *(mandatory)*

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right functional requirements.
  All requirements must be clear, testable, and traceable to specifications.
  If spec is unclear, clarify before proceeding (Constitution Rule).
-->

### Functional Requirements

**Authentication & Authorization:**

- **FR-001**: System MUST allow users to register with email and password credentials
- **FR-002**: System MUST validate email format and enforce password requirements (minimum 8 characters)
- **FR-003**: System MUST prevent duplicate email registrations (reject with clear error message)
- **FR-004**: System MUST implement JWT-based authentication for all protected endpoints
- **FR-005**: System MUST verify JWT signature independently on every API request
- **FR-006**: System MUST return `401 Unauthorized` for missing, invalid, or expired JWT tokens
- **FR-007**: System MUST allow users to log out, clearing their session client-side
- **FR-008**: System MUST persist JWT tokens client-side (localStorage or equivalent) to maintain session across page refreshes

**Task Management:**

- **FR-009**: System MUST allow authenticated users to create tasks with a required title and optional description
- **FR-010**: System MUST store task metadata including `id`, `user_id`, `title`, `description`, `completed`, `created_at`, and `updated_at`
- **FR-011**: System MUST allow users to view only their own tasks; queries MUST be filtered by authenticated user's ID
- **FR-012**: System MUST allow users to update their own tasks (title, description, completed status)
- **FR-013**: System MUST allow users to delete their own tasks
- **FR-014**: System MUST return `403 Forbidden` if a user attempts to access, modify, or delete another user's tasks
- **FR-015**: System MUST return `404 Not Found` if a task does not exist or belongs to another user

**Data Persistence:**

- **FR-016**: System MUST persist all data (users, tasks) in a persistent database
- **FR-017**: System MUST survive server restarts without data loss
- **FR-018**: System MUST maintain data integrity and enforce referential constraints (e.g., task must have valid user_id)

**Error Handling:**

- **FR-019**: System MUST return `400 Bad Request` for invalid request payloads (e.g., missing required fields)
- **FR-020**: System MUST return `422 Unprocessable Entity` for validation errors (e.g., task title exceeds max length)
- **FR-021**: System MUST return `500 Internal Server Error` for unexpected failures; errors MUST be logged server-side
- **FR-022**: System MUST return clear, actionable error messages to the client

### Specification Compliance Check

- [ ] All requirements are traceable to user stories
- [ ] No hidden assumptions or behaviors documented
- [ ] Requirements align with constitution principles
- [ ] Error handling requirements explicitly defined
- [ ] If any requirement is unclear → mark with [NEEDS CLARIFICATION] and resolve before implementation

### Key Entities *(include if feature involves data)*

- **User**: Represents a registered user account; has attributes: `id`, `email` (unique), `password_hash`, `created_at`. Users can own multiple tasks.
- **Task**: Represents a todo task owned by a user; has attributes: `id`, `user_id` (foreign key to User), `title` (required, string), `description` (optional, string), `completed` (boolean, default false), `created_at`, `updated_at`. Each task belongs to exactly one user.

## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: Users can complete account registration and login in under 3 minutes
- **SC-002**: All API endpoints enforce user isolation: 100% of cross-user access attempts are rejected with 403 or 404
- **SC-003**: Data persists across server restarts: 100% of tasks remain intact after backend restart
- **SC-004**: Multi-user isolation is proven: User A and User B can create tasks simultaneously without data bleeding
- **SC-005**: JWT token persists across page refreshes: Users remain authenticated without needing to re-login
- **SC-006**: All task CRUD operations (create, read, update, delete) succeed within 500ms under normal load

## Assumptions

- Users will have stable internet connectivity; offline mode is out of scope for Phase II
- Email addresses are unique identifiers; no account recovery/password reset is required for MVP
- JWT tokens are stored securely in browser (localStorage); token rotation/refresh is out of scope for MVP
- The backend database is PostgreSQL-compatible (or similar relational DB); choice is deferred to implementation planning
- Passwords are hashed using industry-standard algorithms (e.g., bcrypt); no plaintext storage
- Task titles are limited to reasonable length (e.g., 255 characters); enforcement deferred to implementation
- Single task descriptions have reasonable limits (e.g., 5000 characters); enforcement deferred to implementation

## Constraints & Scope

**In Scope:**
- User authentication (signup, login, logout)
- Multi-user task isolation and ownership
- JWT-based authorization on all protected endpoints
- Full task CRUD operations
- Data persistence across server restarts
- Error handling with appropriate HTTP status codes

**Out of Scope:**
- Password reset / account recovery
- Email verification for signup
- OAuth2 / Social login
- Rate limiting
- Two-factor authentication
- Task sharing or collaboration
- Search / filter / sort functionality (Phase I feature, may be re-added in Phase III)
- Offline mode or sync
- Mobile app or native clients (web-only for Phase II)
- Analytics or usage tracking

## Dependencies

- Phase I (CLI Todo App) is complete and serves as reference for task data model
- Repository structure allows Phase II code to live independently in `phases/phase-2-web/`
- Constitution principles (from project CLAUDE.md) are inherited and applied to all requirements
