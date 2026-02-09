# Phase 0 Research: Full-Stack Todo Platform

**Date**: 2026-01-08 | **Feature**: Phase II (002-phase-2-web) | **Status**: Complete

This document resolves technical decisions for Phase II implementation. All research items have been resolved and documented below.

---

## 1. JWT Best Practices in Next.js + FastAPI

### Decision: HTTP-Only Cookies with Dual Token Strategy

**Chosen Approach**:
- Access token (short-lived, 15-30 minutes): Used for API requests
- Refresh token (long-lived, 7 days): Used to obtain new access tokens
- Both tokens stored in **HTTP-only, Secure, SameSite cookies**
- Frontend middleware checks cookie presence (not token content)

**Rationale**:
- HTTP-only cookies prevent XSS attacks (JavaScript cannot access tokens)
- Automatic cookie transmission with requests eliminates manual header injection
- Dual token strategy balances security (short-lived access) and UX (persistent sessions)
- Complies with spec requirement: "JWT tokens client-side (localStorage or equivalent)"
- "Equivalent" interpretation: HTTP-only cookies are superior to localStorage

**Implementation Details**:

**FastAPI Backend** (`backend/core/security.py`):
```python
# Token creation
def create_access_token(data: dict, expires_delta: timedelta = None) -> str
def create_refresh_token(data: dict, expires_delta: timedelta = None) -> str

# Token response includes Set-Cookie headers
@app.post("/auth/login")
async def login(credentials: LoginSchema) -> JSONResponse:
    tokens = create_tokens(user)
    response = JSONResponse({"user": user})
    response.set_cookie(
        key="access_token",
        value=tokens["access"],
        httponly=True,
        secure=True,
        samesite="Strict",
        max_age=1800  # 30 minutes
    )
    response.set_cookie(
        key="refresh_token",
        value=tokens["refresh"],
        httponly=True,
        secure=True,
        samesite="Strict",
        max_age=604800  # 7 days
    )
    return response
```

**Next.js Frontend** (`frontend/middleware.ts`):
```typescript
// Middleware checks for auth cookie presence
import { NextRequest, NextResponse } from "next/server";

export function middleware(request: NextRequest) {
  const token = request.cookies.get("access_token");

  if (!token && request.nextUrl.pathname.startsWith("/dashboard")) {
    return NextResponse.redirect(new URL("/login", request.url));
  }
}

export const config = {
  matcher: ["/dashboard/:path*", "/admin/:path*"]
};
```

**Axios Client** (`frontend/lib/api.ts`):
```typescript
// Cookies automatically sent with each request (no manual header needed)
import axios from "axios";

const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
  withCredentials: true  // Enable cookie transmission
});

// Interceptor handles 401 → refresh token flow
apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      // Attempt token refresh
      await fetch("/api/auth/refresh", { method: "POST" });
      // Retry original request
      return apiClient(error.config);
    }
    return Promise.reject(error);
  }
);
```

**Token Refresh Flow**:
1. Frontend makes API request with access_token cookie
2. Backend validates token; if expired (401), frontend catches error
3. Frontend calls POST /auth/refresh (automatically includes refresh_token cookie)
4. Backend validates refresh token, issues new access_token cookie
5. Frontend retries original request with new token

**Alternatives Considered**:
- **localStorage**: ❌ Vulnerable to XSS (JavaScript can be injected and steal token)
- **sessionStorage**: ❌ Cleared on tab close (poor UX); still vulnerable to XSS
- **Session-based (server-side store)**: ❌ Adds backend statefulness (Redis/Memcached); scales poorly
- **Single long-lived token**: ❌ If compromised, attacker has access for 7 days

**Selected**: HTTP-only cookies with dual token strategy (best security + UX balance)

---

## 2. PostgreSQL + SQLAlchemy Design Patterns

### Decision: SQLAlchemy ORM with Query-Level Filtering

**Chosen Approach**:
- SQLAlchemy 2.0+ with Pydantic models for validation
- Base User and Task models defined with relationships
- Query filtering enforced at ORM level (database-backed, not application-backed)
- Migrations managed by Alembic

**Data Model**:

```python
# backend/models/user.py
from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.USER, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    tasks = relationship("Task", back_populates="owner", cascade="all, delete-orphan")

# backend/models/task.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String(5000), nullable=True)
    completed = Column(Boolean, default=False, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    owner = relationship("User", back_populates="tasks")
```

**Query Filtering Pattern**:

```python
# backend/services/task_service.py
from sqlalchemy.orm import Session
from models import Task

class TaskService:
    @staticmethod
    def get_user_tasks(user_id: int, db: Session) -> list[Task]:
        """Fetch only tasks belonging to the user (query-level filtering)"""
        return db.query(Task).filter(Task.user_id == user_id).all()

    @staticmethod
    def get_task_by_id(task_id: int, user_id: int, db: Session) -> Task | None:
        """Fetch task only if it belongs to the user"""
        return db.query(Task).filter(
            Task.id == task_id,
            Task.user_id == user_id  # Ownership check
        ).first()

    @staticmethod
    def update_task(task_id: int, user_id: int, update_data: dict, db: Session) -> Task:
        """Update task only if user owns it; raise 403 otherwise"""
        task = TaskService.get_task_by_id(task_id, user_id, db)
        if not task:
            raise HTTPException(status_code=403, detail="Not authorized")

        for key, value in update_data.items():
            setattr(task, key, value)
        db.commit()
        return task
```

**Admin Queries**:
```python
# Admin queries omit user_id filter
def get_all_tasks(db: Session) -> list[Task]:
    return db.query(Task).all()
```

**Schema Definitions** (Pydantic for validation + response):

```python
# backend/schemas/task.py
from pydantic import BaseModel, Field
from datetime import datetime

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = Field(None, max_length=5000)

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = Field(None, max_length=5000)
    completed: bool | None = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
```

**Database Connection** (`backend/database.py`):
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/todo_db")
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

**Alternatives Considered**:
- **Raw SQL**: ❌ Error-prone, harder to maintain, no type safety
- **Django ORM**: ❌ Requires Django framework; FastAPI doesn't include it
- **Prisma**: ❌ Good but adds external tool; SQLAlchemy more lightweight
- **Row-Level Security (RLS)**: ✅ PostgreSQL RLS is more secure but adds complexity; query filtering sufficient for MVP

**Selected**: SQLAlchemy 2.0+ with query-level filtering (balance of simplicity + security)

---

## 3. Next.js App Router Route Protection

### Decision: Middleware + AuthContext Pattern

**Chosen Approach**:
- Next.js middleware.ts for cookie validation + route guards
- AuthContext (React Context) for client-side user state
- Protected routes in `app/(dashboard)` route group
- Public routes in `app/(auth)` route group

**Route Structure**:

```typescript
// frontend/app/layout.tsx (Root layout)
import { AuthProvider } from "@/context/AuthContext";

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <AuthProvider>
          {children}
        </AuthProvider>
      </body>
    </html>
  );
}
```

```typescript
// frontend/middleware.ts
import { NextRequest, NextResponse } from "next/server";

export function middleware(request: NextRequest) {
  const accessToken = request.cookies.get("access_token");
  const { pathname } = request.nextUrl;

  // Redirect unauthenticated users trying to access dashboard
  if (!accessToken && pathname.startsWith("/dashboard")) {
    return NextResponse.redirect(new URL("/login", request.url));
  }

  // Redirect authenticated users away from login/register
  if (accessToken && (pathname === "/login" || pathname === "/register")) {
    return NextResponse.redirect(new URL("/dashboard", request.url));
  }

  // Admin route protection
  if (pathname.startsWith("/admin")) {
    // Note: Cookie-level check only; role validation happens on backend
    if (!accessToken) {
      return NextResponse.redirect(new URL("/login", request.url));
    }
  }
}

export const config = {
  matcher: ["/dashboard/:path*", "/admin/:path*", "/login", "/register"]
};
```

```typescript
// frontend/context/AuthContext.tsx
"use client";

import React, { createContext, useState, useCallback, ReactNode } from "react";
import { apiClient } from "@/lib/api";

interface User {
  id: number;
  email: string;
  role: "user" | "admin";
}

interface AuthContextType {
  user: User | null;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  const login = useCallback(async (email: string, password: string) => {
    setIsLoading(true);
    try {
      const response = await apiClient.post("/auth/login", { email, password });
      setUser(response.data.user);
    } finally {
      setIsLoading(false);
    }
  }, []);

  const register = useCallback(async (email: string, password: string) => {
    setIsLoading(true);
    try {
      const response = await apiClient.post("/auth/register", { email, password });
      setUser(response.data.user);
    } finally {
      setIsLoading(false);
    }
  }, []);

  const logout = useCallback(async () => {
    setIsLoading(true);
    try {
      await apiClient.post("/auth/logout");
      setUser(null);
    } finally {
      setIsLoading(false);
    }
  }, []);

  return (
    <AuthContext.Provider value={{ user, isLoading, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = React.useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within AuthProvider");
  }
  return context;
}
```

**Protected Layout** (`app/(dashboard)/layout.tsx`):
```typescript
"use client";

import { useAuth } from "@/context/AuthContext";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
import Sidebar from "@/components/Sidebar";
import Navbar from "@/components/Navbar";

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const { user, isLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && !user) {
      router.push("/login");
    }
  }, [user, isLoading, router]);

  if (isLoading || !user) return <div>Loading...</div>;

  return (
    <div className="flex">
      <Sidebar user={user} />
      <div className="flex-1 flex flex-col">
        <Navbar user={user} />
        <main className="flex-1 p-6">
          {children}
        </main>
      </div>
    </div>
  );
}
```

**Token Persistence Across Refreshes**:
- Cookies are automatically sent by browser with each request
- Frontend middleware validates presence (no need to parse)
- AuthContext is populated on page load via useEffect calling `/auth/me`

```typescript
// frontend/app/layout.tsx (Root layout with session restoration)
"use client";

import { useEffect } from "react";
import { useAuth } from "@/context/AuthContext";
import { apiClient } from "@/lib/api";

function SessionRestoration() {
  const { login: setUser } = useAuth();

  useEffect(() => {
    // Restore user session from backend
    apiClient.get("/auth/me")
      .then(res => setUser(res.data))
      .catch(() => {
        // No session; user not logged in
      });
  }, []);

  return null;
}

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <SessionRestoration />
        {children}
      </body>
    </html>
  );
}
```

**Alternatives Considered**:
- **No middleware**: ❌ Unprotected routes would load before redirect (security risk + poor UX)
- **useEffect-only protection**: ⚠️ Routes load before auth check; whitespace flicker
- **JWT stored in localStorage**: ❌ Vulnerable to XSS; tokens should be in cookies

**Selected**: Middleware + AuthContext + cookie-based persistence (secure + smooth UX)

---

## 4. FastAPI Dependency Injection for Auth

### Decision: FastAPI Dependencies + Bearer Token Pattern

**Chosen Approach**:
- FastAPI's `Depends()` for dependency injection
- Extract user_id from JWT claims in dependencies
- Role-based access control in endpoint handlers
- Clear error responses (401, 403)

**Implementation**:

```python
# backend/app/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentialDetails
from jose import jwt, JWTError
import os

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthCredentialDetails = Depends(security)) -> dict:
    """Extract and validate JWT token from Authorization header"""
    token = credentials.credentials
    try:
        payload = jwt.decode(token, os.getenv("JWT_SECRET"), algorithms=["HS256"])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"user_id": user_id, "role": payload.get("role", "user")}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

def get_admin(current_user: dict = Depends(get_current_user)) -> dict:
    """Enforce admin role"""
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user
```

**Wait—Correction**: User input specifies **HTTP-only cookies**, not Bearer tokens in Authorization headers. Let me revise:

```python
# backend/app/dependencies.py (CORRECTED for HTTP-only cookies)
from fastapi import Depends, HTTPException, status, Request
from jose import jwt, JWTError
import os

def get_current_user(request: Request) -> dict:
    """Extract JWT from HTTP-only cookie"""
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")

    try:
        payload = jwt.decode(token, os.getenv("JWT_SECRET"), algorithms=["HS256"])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"user_id": user_id, "role": payload.get("role", "user")}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

def get_admin(current_user: dict = Depends(get_current_user)) -> dict:
    """Enforce admin role"""
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user
```

**Endpoint Usage**:

```python
# backend/api/v1/endpoints/tasks.py
from fastapi import APIRouter, Depends, HTTPException, status
from dependencies import get_current_user
from services.task_service import TaskService
from schemas.task import TaskCreate, TaskUpdate, TaskResponse

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/", response_model=list[TaskResponse])
def list_tasks(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get all tasks for authenticated user (user-scoped)"""
    tasks = TaskService.get_user_tasks(current_user["user_id"], db)
    return tasks

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: TaskCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new task for authenticated user"""
    return TaskService.create_task(current_user["user_id"], task_in, db)

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_in: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update task (only if user owns it)"""
    task = TaskService.get_task_by_id(task_id, current_user["user_id"], db)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskService.update_task(task_id, current_user["user_id"], task_in, db)

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete task (only if user owns it)"""
    task = TaskService.get_task_by_id(task_id, current_user["user_id"], db)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    TaskService.delete_task(task_id, db)
    return None
```

**Admin Endpoints**:

```python
# backend/api/v1/endpoints/admin.py
from fastapi import APIRouter, Depends
from dependencies import get_admin

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/users", dependencies=[Depends(get_admin)])
def list_all_users(admin: dict = Depends(get_admin), db: Session = Depends(get_db)):
    """List all users (admin only)"""
    return db.query(User).all()

@router.get("/all-tasks", dependencies=[Depends(get_admin)])
def list_all_tasks(admin: dict = Depends(get_admin), db: Session = Depends(get_db)):
    """List all tasks (admin only)"""
    return db.query(Task).all()
```

**CORS + Middleware Configuration**:

```python
# backend/app/middleware.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

def setup_middleware(app: FastAPI):
    # Trust host (for production)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "yourdomain.com"])

    # CORS configuration (allow frontend origin)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],  # Frontend URL
        allow_credentials=True,  # Allow cookies
        allow_methods=["*"],
        allow_headers=["*"],
    )
```

**Alternatives Considered**:
- **Session-based (server-side)**: ❌ Adds statefulness; doesn't scale
- **No role checking**: ❌ Admin endpoints accessible to anyone with valid token
- **Sync-only endpoints**: ✅ Works; async in FastAPI is optional

**Selected**: FastAPI Dependencies + HTTP-only cookie extraction (clean, type-safe, scalable)

---

## 5. Error Handling: Spec-Compliant HTTP Status Codes

### Decision: Consistent HTTP Status Codes + Clear Messages

**Chosen Implementation**:

```python
# backend/app/middleware.py (global error handling)
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException
import logging

logger = logging.getLogger(__name__)

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Return JSON errors for all HTTP exceptions"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Catch unexpected errors and return 500"""
    logger.error(f"Unexpected error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "status_code": 500
        }
    )
```

**Error Codes Used** (from spec FR-019 through FR-022):

| Status | Scenario | Example |
|--------|----------|---------|
| 200 | Success | GET /tasks returns task list |
| 201 | Resource created | POST /tasks creates task |
| 204 | No content | DELETE /tasks/{id} succeeds |
| 400 | Bad request | Missing required field in POST body |
| 401 | Unauthorized | Missing/invalid JWT token |
| 403 | Forbidden | User tries to access another user's task |
| 404 | Not found | Task doesn't exist or belongs to another user |
| 422 | Unprocessable entity | Task title exceeds max length |
| 500 | Server error | Database connection fails (logged server-side) |

**Frontend Error Display**:

```typescript
// frontend/lib/api.ts (error handler)
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const status = error.response?.status;
    const message = error.response?.data?.error || "An error occurred";

    // Log for debugging
    console.error(`API Error [${status}]: ${message}`);

    // Return rejection so caller can handle
    return Promise.reject({ status, message, error });
  }
);

// frontend/components/TaskForm.tsx (error display in UI)
async function handleCreateTask(e: FormEvent) {
  try {
    await apiClient.post("/tasks", { title, description });
    setError(null);
    // Refresh task list
  } catch ({ status, message }) {
    switch (status) {
      case 400:
        setError("Invalid input. Please check your fields.");
        break;
      case 401:
        // Handled by middleware; user redirected to login
        break;
      case 403:
        setError("You don't have permission to perform this action.");
        break;
      case 422:
        setError(`Validation error: ${message}`);
        break;
      case 500:
        setError("Server error. Please try again later.");
        break;
      default:
        setError(message);
    }
  }
}
```

**Alternatives Considered**:
- **Custom error codes**: ❌ Non-standard; clients don't know how to handle
- **Error strings only**: ❌ Hard for clients to branch logic based on error type
- **No error logging**: ❌ Cannot debug production issues

**Selected**: Spec-compliant HTTP status codes + user-friendly messages (standard + maintainable)

---

## Summary of Research Findings

| Topic | Decision | Rationale |
|-------|----------|-----------|
| **JWT Storage** | HTTP-only cookies (access + refresh) | XSS protection + automatic transmission |
| **ORM Strategy** | SQLAlchemy 2.0+ with query filtering | Type safety + query-level security |
| **Route Protection** | Middleware + AuthContext + cookies | Secure + smooth UX + persistent sessions |
| **Auth in FastAPI** | Dependencies + cookie extraction | Clean, type-safe, FastAPI-native |
| **Error Handling** | Spec-compliant HTTP status codes | Standard + maintainable + client-friendly |

**All NEEDS CLARIFICATION items from plan.md resolved.**

**Phase 1 (Design & Contracts) ready to proceed.**

