# Quickstart Guide: Full-Stack AI Todo Web Application

## Prerequisites

- Node.js 18+ for frontend development
- Python 3.11+ for backend development
- PostgreSQL (with Neon account configured)
- Docker (optional, for containerized development)
- Git for version control

## Environment Setup

### Backend (FastAPI)

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables in `.env`:
```bash
DATABASE_URL="postgresql+asyncpg://username:password@localhost/dbname"
SECRET_KEY="your-secret-key-here"
ALGORITHM="RS256"
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
```

5. Run database migrations:
```bash
alembic upgrade head
```

6. Start the backend server:
```bash
uvicorn app.main:app --reload --port 8000
```

### Frontend (Next.js)

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set up environment variables in `.env.local`:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Start the development server:
```bash
npm run dev
```

## API Endpoints

The backend serves API endpoints under `/api/v1/`:

- Authentication: `/api/v1/auth/`
- User management: `/api/v1/users/`
- Task management: `/api/v1/tasks/`
- Admin endpoints: `/api/v1/admin/`

API documentation is available at `http://localhost:8000/docs`

## Database Models

### User Model
- `id`: UUID primary key
- `email`: Unique email address
- `password_hash`: BCrypt hashed password
- `full_name`: User's full name
- `role`: Enum ('user', 'admin')
- `avatar_url`: Optional profile picture URL
- `is_active`: Boolean indicating account status

### Task Model
- `id`: UUID primary key
- `title`: Task title
- `description`: Optional detailed description
- `category`: Task category
- `priority`: Enum ('low', 'medium', 'high', 'urgent')
- `completed`: Boolean indicating completion status
- `owner_id`: Foreign key to User

## Authentication Flow

1. **Registration**: POST to `/api/v1/auth/register`
2. **Login**: POST to `/api/v1/auth/login` (sets HTTP-only cookies)
3. **Access Protected Routes**: Include JWT in requests (handled automatically by cookies)
4. **Token Refresh**: POST to `/api/v1/auth/refresh` when access token expires
5. **Logout**: POST to `/api/v1/auth/logout` (clears cookies)

## Role-Based Access

- **Regular Users**: Can manage only their own profile and tasks
- **Admin Users**: Can view all users and tasks in read-only mode (no modification rights)

## Development Commands

### Backend
```bash
# Run tests
pytest

# Format code
black .

# Lint code
flake8

# Run with coverage
pytest --cov=app
```

### Frontend
```bash
# Run tests
npm test

# Build for production
npm run build

# Format code
npm run format

# Lint code
npm run lint
```

## Troubleshooting

### Common Issues
1. **Database Connection**: Ensure PostgreSQL is running and credentials are correct
2. **JWT Expiry**: Access tokens expire after 15 minutes; refresh tokens after 7 days
3. **CORS Errors**: Check that frontend and backend domains match the configured CORS settings
4. **Cookie Issues**: Ensure both frontend and backend are served over the same protocol (HTTP/HTTPS)

### Resetting Development Data
```bash
# Reset database
alembic downgrade base
alembic upgrade head

# Or recreate from scratch
dropdb todo_app_test
createdb todo_app_test
```