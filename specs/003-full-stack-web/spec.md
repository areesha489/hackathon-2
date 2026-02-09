# Specification: Full-Stack AI Todo Web Application

## Overview

This specification outlines the requirements for building a production-ready, multi-user, role-based Todo web application featuring a clean backend with FastAPI and PostgreSQL, alongside a modern Next.js frontend with robust authentication.

## User Scenarios & Testing

### Primary User Flows

1. **Registration and Login Flow**
   - New users can register with email and password
   - Existing users can log in securely
   - Users are authenticated via JWT tokens stored in HTTP-only cookies
   - Session management works seamlessly across page refreshes

2. **Task Management Flow**
   - Authenticated users can create, read, update, and delete their own tasks
   - Users can categorize and prioritize tasks
   - Users can mark tasks as completed/incomplete
   - Users can view their dashboard with an overview of their tasks

3. **Admin Dashboard Flow**
   - Admin users can view all users and tasks in the system
   - Admin users have read-only access to user data
   - Admin users cannot delete user data

### Edge Cases

- Attempting to access protected routes without authentication redirects to login
- Attempting to access resources without proper permissions shows unauthorized error
- Invalid credentials during login show appropriate error messages
- Password reset functionality for forgotten passwords

## Functional Requirements

### Authentication System
- Users can register with a valid email address and secure password
- Passwords must meet minimum strength requirements (at least 8 characters)
- Users can log in with their credentials
- Authentication uses JWT tokens with access tokens expiring in 15 minutes and refresh tokens expiring in 7 days
- Tokens are stored in HTTP-only cookies for security
- Users can log out, which invalidates their session

### User Management
- Users have profiles with email, full name, role, avatar URL, and activation status
- Regular users can update their own profile information
- Admin users have elevated permissions as defined in the access control system
- User accounts are uniquely identified by UUID

### Task Management
- Users can create tasks with title, description, category, and priority
- Users can only manage tasks they own
- Tasks have a completion status that can be toggled
- Users can view, edit, and delete their own tasks
- Tasks are uniquely identified by UUID

### Role-Based Access Control
- Regular users can only access their own profile and tasks
- Admin users can view all users and tasks in read-only mode
- Admin users cannot delete user data
- Access control is enforced at both the API and UI levels

### API Endpoints
- Registration endpoint: POST /api/v1/auth/register
- Login endpoint: POST /api/v1/auth/login
- Logout endpoint: POST /api/v1/auth/logout
- Token refresh endpoint: POST /api/v1/auth/refresh
- User profile endpoint: GET/PUT /api/v1/users/me
- Tasks endpoints: GET/POST/PUT/DELETE /api/v1/tasks
- Admin endpoints: GET /api/v1/admin/users and /api/v1/admin/tasks (admin only)

## Success Criteria

- Users can register and authenticate within 30 seconds
- 95% of user actions (creating, updating, deleting tasks) complete within 2 seconds
- System supports at least 100 concurrent users without performance degradation
- Zero security vulnerabilities related to authentication or authorization
- 99% uptime for authenticated user sessions
- All user data remains private and accessible only to the owning user or admins with read-only access

## Key Entities

- **User**: Identified by UUID, with email, password hash, full name, role, avatar URL, active status, and creation timestamp
- **Task**: Identified by UUID, with title, description, category, priority, completion status, owner ID (foreign key to user), and creation timestamp
- **Session**: JWT tokens for access and refresh, managed via HTTP-only cookies

## Constraints

- The application must use PostgreSQL via Neon as the database
- Authentication must use JWT tokens stored in HTTP-only cookies
- Frontend must be built with Next.js App Router
- Backend must be built with FastAPI
- No localStorage should be used for storing tokens
- No duplicate folder structures allowed
- All routes must be functional (no broken routes)

## Assumptions

- Users have access to a modern web browser that supports JavaScript and cookies
- Network connectivity is available for authentication and data synchronization
- Users will follow standard security practices for password management
- The Neon PostgreSQL service will be properly configured with connection pooling