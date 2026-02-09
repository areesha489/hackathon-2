---
id: 1
title: Phase II specification
stage: spec
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: phase-2-web
branch: 002-phase-2-web
user: Siddiqui
command: /sp.specify
labels: ["authentication","multi-user","jwt","specification"]
links:
  spec: specs/002-phase-2-web/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-phase-2-web/spec.md
  - specs/002-phase-2-web/checklists/requirements.md
tests:
  - Specification quality checklist: PASS (all items)
---

## Prompt

# Evolution of Todo — Phase Organization & Phase II Specification

## Status
- Constitution: ✅ Approved (no changes required)
- Phase I: ✅ Completed (CLI Todo App)
- Current Goal: Re-organize repository + Specify & Plan Phase II

---

## PART A — Repository Re-Organization (Structural Spec)

### Objective
Clearly separate project evolution by phases while keeping a single monorepo compatible with Spec-Kit + Claude Code.

### Required Folder Structure
/hackathon-todo
├── constitution.md
├── .spec-kit/
├── specs/
│ ├── overview.md
│ ├── phases/
│ │ ├── phase-1-cli.md
│ │ └── phase-2-web.md
│ ├── features/
│ ├── api/
│ ├── database/
│ └── ui/
├── phases/
│ ├── phase-1-cli/
│ │ ├── src/ # existing CLI todo code
│ │ ├── README.md
│ │ └── CLAUDE.md
│ └── phase-2-web/
│ ├── frontend/ # Next.js app
│ ├── backend/ # FastAPI app
│ ├── README.md
│ └── CLAUDE.md
├── README.md
└── CLAUDE.md

### Rules
- Phase I code MUST live only inside `phases/phase-1-cli`
- Phase II code MUST live only inside `phases/phase-2-web`
- No shared `src/` at root
- Specs stay centralized in `/specs`
- Claude Code must never move files across phases unless spec says so

---

## PART B — Phase II Specification (WHAT to Build)

### Phase Name
**Phase II — Full-Stack Multi-User Todo Web App**

### Objective
Transform CLI Todo into a persistent, authenticated, multi-user web application.

---

## Core Features (Mandatory)

### Authentication
- User signup & login
- JWT-based authentication
- Every API request requires a valid token
- Backend must verify JWT independently

### Task Ownership Rules
- Every task belongs to exactly one user
- A user can ONLY:
  - view their own tasks
  - modify their own tasks
  - delete their own tasks

### Task Operations
- Add task
- Update task
- Delete task
- List tasks
- Mark task complete / incomplete

---

## Data Rules (Database Spec)

### Entities
- User (managed by auth system)
- Task

### Task Fields
- id
- user_id
- title (required)
- description (optional)
- completed (boolean)
- created_at
- updated_at

### Constraints
- All queries MUST be filtered by authenticated user
- No endpoint may return cross-user data

---

## API Behavior Spec

### Authentication
- Token required in `Authorization: Bearer <JWT>`
- Missing/invalid token → `401 Unauthorized`

### Authorization
- Token user_id MUST match task owner
- Violation → `403 Forbidden`

### Error Handling
- Task not found → `404`
- Invalid payload → `422`
- Auth failure → `401`

---

## PART C — Phase II Planning (HOW to Build)

### Step 1 — Specs First
Create / update:
- `specs/overview.md` → mark current phase = Phase II
- `specs/features/task-crud.md`
- `specs/features/authentication.md`
- `specs/api/rest-endpoints.md`
- `specs/database/schema.md`
- `specs/ui/pages.md`

No implementation before specs are complete.

## Response snapshot

✅ **Phase II Specification Complete**

Successfully created comprehensive specification for Phase II on branch `002-phase-2-web`:

**Specification Generated:**
- **File**: `specs/002-phase-2-web/spec.md`
- **Status**: Ready for planning
- **Quality**: All checklist items passed

**Key Content:**
1. **4 User Stories (P1/P2 priority)**
   - User Registration & Authentication (P1)
   - Create, View, Manage Personal Tasks (P1)
   - Mark Tasks Complete/Incomplete (P1)
   - Logout & Session Management (P2)

2. **22 Functional Requirements**
   - 8 Authentication & Authorization requirements
   - 7 Task Management requirements
   - 3 Data Persistence requirements
   - 4 Error Handling requirements

3. **6 Measurable Success Criteria**
   - User registration/login UX (< 3 min)
   - User isolation enforcement (100%)
   - Data persistence across restarts
   - Multi-user simultaneous task creation
   - JWT token persistence across refreshes
   - Performance targets (< 500ms)

4. **Clear Scope Boundaries**
   - **In Scope**: Auth, Task CRUD, multi-user isolation, JWT, data persistence
   - **Out of Scope**: Password reset, OAuth2, rate limiting, 2FA, search/filter, offline mode

5. **Documented Assumptions**
   - Internet connectivity assumed
   - Email as unique identifier
   - Standard password hashing (bcrypt)
   - Reasonable field length limits
   - PostgreSQL-compatible database

6. **7 Edge Cases Identified**
   - Duplicate email registration
   - JWT expiration handling
   - Token tampering detection
   - Concurrent requests
   - Data corruption scenarios

**Quality Checklist:** ✅ All items passed
- No implementation details
- User-focused requirements
- All requirements testable and unambiguous
- Success criteria measurable and technology-agnostic
- Scope clearly bounded
- All assumptions documented

## Outcome

- ✅ Impact: Phase II specification establishes clear, testable requirements for full-stack web transformation. Enables planning phase with well-defined acceptance criteria.
- 🧪 Tests: Specification quality checklist: PASS (all items validated)
- 📁 Files: specs/002-phase-2-web/spec.md, specs/002-phase-2-web/checklists/requirements.md
- 🔁 Next prompts: `/sp.plan` to create architecture and implementation plan
- 🧠 Reflection: Specification balances comprehensive coverage (22 requirements, 4 stories) with clear MVP scope. Multi-user isolation and JWT authentication positioned as P1. Room for Phase III enhancements (search, OAuth2, 2FA) clearly documented.

## Evaluation notes (flywheel)

- Failure modes observed: None; PowerShell script branch creation succeeded on first execution
- Graders run and results (PASS/FAIL): Specification quality checklist: PASS
- Prompt variant (if applicable): None; initial specification satisfied all requirements
- Next experiment: Proceed to `/sp.plan` for architecture design of FastAPI backend + Next.js frontend
