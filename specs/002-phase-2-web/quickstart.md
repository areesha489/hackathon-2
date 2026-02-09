# Quickstart: Local Development Setup

**Last Updated**: 2026-01-08 | **Status**: Ready for Phase II Implementation

This guide sets up both backend (FastAPI) and frontend (Next.js) for local development.

---

## Prerequisites

- **Python**: 3.11 or higher
- **Node.js**: 20+ with npm
- **PostgreSQL**: 14+ (local or Docker)
- **Git**: Latest version
- **Code Editor**: VS Code or similar

---

## Part 1: PostgreSQL Setup

### Option A: Local PostgreSQL

**macOS (Homebrew)**:
```bash
brew install postgresql
brew services start postgresql
```

**Linux (Ubuntu/Debian)**:
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
```

**Windows (WSL2)**:
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo service postgresql start
```

### Option B: Docker

```bash
docker run --name todo-postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_USER=todouser -e POSTGRES_DB=todo_db -p 5432:5432 -d postgres:15
```

### Verify Connection

```bash
psql -U todouser -d todo_db -h localhost
```

You should see the PostgreSQL prompt: `todo_db=#`

---

## Part 2: Backend Setup (FastAPI)

### 1. Clone & Navigate

```bash
cd phases/phase-2-web/backend
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**requirements.txt** (to be created in Phase II):
```
fastapi==0.104.0
uvicorn==0.24.0
sqlalchemy==2.0.20
alembic==1.12.0
pydantic==2.4.0
pydantic-settings==2.0.0
python-jose==3.3.0
passlib==1.7.4
bcrypt==4.1.0
python-multipart==0.0.6
pytest==7.4.0
httpx==0.25.0
psycopg2-binary==2.9.9
```

### 4. Configure Environment

Create `.env` file in `backend/` directory:

```env
# Database
DATABASE_URL=postgresql://todouser:postgres@localhost:5432/todo_db

# JWT
JWT_SECRET=your-super-secret-jwt-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS
CORS_ORIGINS=["http://localhost:3000"]

# Server
DEBUG=True
LOG_LEVEL=info
```

**Important**: Change `JWT_SECRET` to a random string in production.

### 5. Run Database Migrations

```bash
alembic upgrade head
```

This creates the `users` and `tasks` tables.

### 6. Start Backend Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

**API Documentation**:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 7. Test Backend (Optional)

```bash
pytest tests/ -v
```

---

## Part 3: Frontend Setup (Next.js)

### 1. Navigate to Frontend

```bash
cd ../frontend
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Configure Environment

Create `.env.local` file in `frontend/` directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 4. Start Frontend Dev Server

```bash
npm run dev
```

**Expected Output**:
```
> next dev

▲ Next.js 14.0.0
- Local:        http://localhost:3000
```

**Application**: http://localhost:3000

### 5. Test Frontend (Optional)

```bash
npm run test
```

---

## Part 4: Verify Full Stack

### 1. Access Frontend

Open http://localhost:3000 in your browser.

**Expected**: Login/register page loads (or redirects to login)

### 2. Register User

1. Click "Register"
2. Enter email and password
3. Click "Register"
4. **Expected**: Redirects to dashboard (empty task list)

### 3. Create Task

1. Click "Add Task"
2. Enter title: "Test Task"
3. Enter description: "This is a test"
4. Click "Create"
5. **Expected**: Task appears in the list

### 4. Mark Task Complete

1. Click checkbox next to task
2. **Expected**: Task marked as complete (visual change)

### 5. Refresh Page

1. Press F5 to refresh
2. **Expected**: Task list and completion state persists (JWT token retained via cookies)

### 6. Logout

1. Click "Logout"
2. **Expected**: Redirects to login page; cannot access dashboard without logging in again

### 7. Multi-User Test (Optional)

1. Open incognito window
2. Register second user with different email
3. Verify first user's tasks NOT visible to second user

---

## Troubleshooting

### Backend Issues

**"Connection refused on localhost:5432"**:
- Verify PostgreSQL is running
- Check DATABASE_URL in .env
- Try: `psql -U todouser -d todo_db -h localhost` to test connection

**"ModuleNotFoundError: No module named 'fastapi'"**:
- Ensure virtual environment is activated
- Run: `pip install -r requirements.txt`

**"CORS error from frontend"**:
- Verify CORS_ORIGINS in .env includes frontend URL
- Backend CORS middleware must allow http://localhost:3000

### Frontend Issues

**"Cannot GET /dashboard"**:
- Backend not running on http://localhost:8000
- Verify NEXT_PUBLIC_API_URL in .env.local

**"Blank page / hydration mismatch"**:
- Clear browser cache: Ctrl+Shift+Delete (Chrome)
- Restart Next.js dev server: `npm run dev`

**"Cookies not persisting"**:
- Verify backend sets HttpOnly cookies
- Check browser DevTools → Application → Cookies

### Database Issues

**"Database does not exist"**:
```bash
psql -U todouser -h localhost
CREATE DATABASE todo_db;
```

**"Permission denied"**:
- Verify user credentials in .env
- Check PostgreSQL user permissions: `psql -U postgres` → `\du`

---

## Development Workflow

### Terminal 1: Backend

```bash
cd phases/phase-2-web/backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app.main:app --reload
```

### Terminal 2: Frontend

```bash
cd phases/phase-2-web/frontend
npm run dev
```

### Terminal 3: Database (if needed)

```bash
psql -U todouser -d todo_db -h localhost
```

---

## Next Steps

1. **Verify local setup**: Complete Part 4 troubleshooting guide
2. **Run tests**: `cd backend && pytest tests/` + `cd frontend && npm test`
3. **Proceed to Phase II implementation**: `/sp.tasks`

---

## Key Endpoints (for Testing)

### Authentication

```bash
# Register
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "Pass123!"}'

# Login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "Pass123!"}' \
  -c cookies.txt

# Current User
curl http://localhost:8000/api/v1/auth/me \
  -b cookies.txt

# Logout
curl -X POST http://localhost:8000/api/v1/auth/logout \
  -b cookies.txt
```

### Tasks

```bash
# List tasks (requires auth)
curl http://localhost:8000/api/v1/tasks \
  -b cookies.txt

# Create task (requires auth)
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Task", "description": "A test"}' \
  -b cookies.txt

# Update task (requires auth)
curl -X PUT http://localhost:8000/api/v1/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}' \
  -b cookies.txt

# Delete task (requires auth)
curl -X DELETE http://localhost:8000/api/v1/tasks/1 \
  -b cookies.txt
```

---

## Production Checklist (Not for Local Dev)

- [ ] Change JWT_SECRET to cryptographically random value
- [ ] Set DEBUG=False
- [ ] Use production DATABASE_URL (e.g., Neon)
- [ ] Enable HTTPS (CORS_ORIGINS must include https://)
- [ ] Configure session cookie domain
- [ ] Set up monitoring/logging
- [ ] Run security audit (dependabot, snyk)
- [ ] Load test (k6, locust)

