---
id: 1
title: phase-ii-full-stack-todo-app
stage: spec
date_iso: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-full-stack-web
branch: 003-full-stack-web
user: siddiqui
command: /sp.specify
labels: ["specification", "full-stack", "todo-app", "authentication"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs/003-full-stack-web/spec.md
  - specs/003-full-stack-web/checklists/requirements.md
tests_yaml: []
prompt_text: "# Phase II – Full-Stack AI Todo Web Application\n\n## Objective\n\nBuild a **production-ready**, **multi-user**, **role-based** Todo web application with:\n\n* Clean **Backend** (FastAPI + PostgreSQL via Neon)\n* Proper **Frontend** (Next.js App Router only)\n* Stable **Authentication** (JWT access + refresh via HTTP-only cookies)\n* Complete **Dashboard UI**\n* **Zero broken routes**, **no duplicate folders**, **no mock data**\n\n---\n\n## Tech Stack (FINAL)\n\n### Backend\n\n* **FastAPI**\n* **PostgreSQL (Neon only)**\n* **SQLAlchemy 2.0 + Alembic**\n* **JWT (Access + Refresh)**\n* **Pydantic v2**\n\n### Frontend\n\n* **Next.js (App Router only)**\n* **TypeScript**\n* **Tailwind CSS**\n* **JWT via Cookies (no localStorage)**\n\n---\n\n## Folder Rules (STRICT – NO EXCEPTIONS)\n\n❌ Do NOT duplicate `api/` and `app/`\n❌ Do NOT create empty folders\n❌ Do NOT use SQLite\n\n✅ Backend root: `backend/app`\n✅ API root: `backend/app/api/v1`\n\n---\n\n## Backend Architecture (Clean & Scalable)\n\n```\nbackend/\n└── app/\n    ├── main.py\n    ├── core/\n    │   ├── config.py          # env, settings\n    │   ├── security.py        # JWT, hashing\n    │   └── database.py        # PostgreSQL session\n    │\n    ├── models/\n    │   ├── user.py\n    │   └── task.py\n    │\n    ├── schemas/\n    │   ├── user.py\n    │   ├── task.py\n    │   └── auth.py\n    │\n    ├── services/\n    │   ├── auth_service.py\n    │   ├── user_service.py\n    │   └── task_service.py\n    │\n    ├── api/\n    │   └── v1/\n    │       ├── api.py\n    │       ├── auth.py\n    │       ├── users.py\n    │       ├── tasks.py\n    │       └── admin.py\n    │\n    ├── middleware/\n    │   ├── auth.py            # token validation\n    │   └── role.py            # admin/user check\n    │\n    └── utils/\n        └── deps.py            # reusable dependencies\n```\n\n---\n\n## Database Design (PostgreSQL – Neon)\n\n### Users Table\n\n| Field         | Type      | Notes            |\n| ------------- | --------- | ---------------- |\n| id            | UUID      | Primary Key      |\n| email         | varchar   | unique, indexed  |\n| password_hash | text      | bcrypt           |\n| full_name     | varchar   | required         |\n| role          | enum      | `admin` / `user` |\n| avatar_url    | text      | optional         |\n| is_active     | boolean   | default true     |\n| created_at    | timestamp | auto             |\n|\n### Tasks Table\n\n| Field       | Type      | Notes         |\n| ----------- | --------- | ------------- |\n| id          | UUID      | Primary Key   |\n| title       | varchar   | required      |\n| description | text      | optional      |\n| category    | varchar   | required      |\n| priority    | varchar   | required      |\n| completed   | boolean   | default false |\n| owner_id    | UUID      | FK → users.id |\n| created_at  | timestamp | auto          |\n\n---\n\n## Authentication Flow (Backend)\n\n1. **Register**\n\n   * Validate email, password strength\n   * Hash password\n   * Default role = `user`\n\n2. **Login**\n\n   * Verify credentials\n   * Issue:\n\n     * Access Token (15 min)\n     * Refresh Token (7 days)\n   * Store both in **HTTP-only cookies**\n\n3. **Middleware**\n\n   * Validate JWT\n   * Attach `current_user`\n   * Enforce role-based access\n\n---\n\n## Role-Based Access Rules\n\n### User\n\n* Can manage **only own tasks**\n* Can update own profile\n\n### Admin\n\n* Read-only access to:\n\n  * All users\n  * All tasks\n* Cannot delete user data\n\n---\n\n## API Endpoints (Swagger Visible)\n\n### Auth\n\n* `POST /api/v1/auth/register`\n* `POST /api/v1/auth/login`\n* `POST /api/v1/auth/logout`\n* `POST /api/v1/auth/refresh`\n\n### Users\n\n* `GET /api/v1/users/me`\n* `PUT /api/v1/users/me`\n\n### Tasks\n\n* `GET /api/v1/tasks`\n* `POST /api/v1/tasks`\n* `PUT /api/v1/tasks/{id}`\n* `DELETE /api/v1/tasks/{id}`\n\n### Admin (Role: admin only)\n\n* `GET /api/v1/admin/users`\n* `GET /api/v1/admin/tasks`\n\n---\n\n## Frontend Architecture (Next.js App Router)\n\n```\nfrontend/\n└── app/\n    ├── layout.tsx\n    ├── page.tsx              # Landing page\n    │\n    ├── auth/\n    │   ├── login/page.tsx\n    │   └── register/page.tsx\n    │\n    ├── dashboard/\n    │   ├── layout.tsx        # sidebar + topbar\n    │   ├── page.tsx          # overview\n    │   ├── tasks/page.tsx\n    │   ├── profile/page.tsx\n    │   └── admin/page.tsx\n    │\n    ├── components/\n    │   ├── Sidebar.tsx\n    │   ├── Topbar.tsx\n    │   └── TaskCard.tsx\n    │\n    ├── lib/\n    │   ├── api.ts            # fetch wrapper\n    │   └── auth.ts           # auth helpers\n```\n\n---\n\n## Frontend Behavior Rules\n\n* ❌ No direct token access\n* ✅ Cookies only\n* ✅ Server Components for data fetch\n* ✅ Client Components only for forms & interactivity\n\n---\n\n## Validation Rules\n\n### Frontend\n\n* Email format check\n* Password length ≥ 8\n* Required fields\n\n### Backend\n\n* Duplicate emai"
response_text: "Created specification for the Phase II Full-Stack AI Todo Web Application with focus on multi-user, role-based functionality. The specification includes user scenarios for registration/login, task management, and admin dashboard flows. Defined functional requirements covering authentication system, user management, task management, and role-based access control. Set success criteria for performance, security, and availability. Created quality checklist to validate the specification."
outcome: "Specification created successfully at specs/003-full-stack-web/spec.md with accompanying quality checklist at specs/003-full-stack-web/checklists/requirements.md. Ready for planning phase."
evaluation: "Specification meets all requirements with clear user scenarios, testable functional requirements, and measurable success criteria. Quality checklist confirms all validation items are satisfied."
---

# Phase II Full-Stack AI Todo Web Application Specification

## Summary of Work Completed

Created comprehensive specification for the Phase II Full-Stack AI Todo Web Application with the following key elements:

- Multi-user, role-based Todo application with clean backend (FastAPI + PostgreSQL) and modern frontend (Next.js App Router)
- Secure authentication system using JWT tokens with HTTP-only cookies
- Complete dashboard UI with role-based access controls
- Well-defined API endpoints and database schema
- User scenarios for registration/login, task management, and admin functionality
- Testable functional requirements and measurable success criteria

## Files Created

- `specs/003-full-stack-web/spec.md` - Main specification document
- `specs/003-full-stack-web/checklists/requirements.md` - Quality validation checklist

## Next Steps

Ready to proceed to the planning phase (`/sp.plan`) to design the implementation architecture.