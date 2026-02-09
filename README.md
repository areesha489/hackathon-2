# Full-Stack AI Todo Web Application

A production-ready, multi-user, role-based Todo web application with FastAPI backend and Next.js frontend, featuring JWT-based authentication with HTTP-only cookies.

## Features

- **Multi-user support**: Each user has their own account and tasks
- **Role-based access control**: Regular users and admin users with different permissions
- **Secure authentication**: JWT tokens with HTTP-only cookies, password hashing with bcrypt
- **Task management**: Create, read, update, and delete tasks with categories and priorities
- **Admin dashboard**: View all users and tasks in read-only mode
- **Responsive UI**: Modern UI built with Next.js and Tailwind CSS

## Tech Stack

### Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL (via Neon) with SQLAlchemy ORM
- **Authentication**: JWT tokens with HTTP-only cookies
- **Security**: Password hashing with bcrypt, input validation
- **Migration**: Alembic

### Frontend
- **Framework**: Next.js 14+ with App Router
- **Styling**: Tailwind CSS
- **Language**: TypeScript

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment and activate it:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file based on `.env.example` and configure your settings:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run database migrations:
```bash
alembic upgrade head
```

6. Start the backend server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file and configure:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Start the development server:
```bash
npm run dev
```

## API Documentation

The API documentation is available at `/docs` when the backend is running.

## Project Structure

```
backend/
├── app/
│   ├── core/           # Configuration, security, database
│   ├── models/         # SQLAlchemy models
│   ├── schemas/        # Pydantic schemas
│   ├── services/       # Business logic
│   ├── api/v1/         # API routes
│   ├── middleware/     # Middleware functions
│   └── utils/          # Utility functions
└── alembic/            # Database migrations

frontend/
├── app/                # Next.js app router pages
├── components/         # React components
├── lib/                # Utilities and API client
└── public/             # Static assets
```

## Security Features

- Passwords are hashed using bcrypt
- JWT tokens are stored in HTTP-only cookies
- Role-based access control ensures users can only access their own data
- Input validation and sanitization
- Protection against common web vulnerabilities

## Role Permissions

- **Regular Users**:
  - Manage their own profile
  - Create, read, update, and delete their own tasks
  - Mark tasks as completed/incomplete

- **Admin Users**:
  - View all users in read-only mode
  - View all tasks in read-only mode
  - Cannot modify or delete user data

## Testing

Backend tests are located in the `backend/tests/` directory. Run them with:

```bash
cd backend
pytest
```

## Deployment

For production deployment:

1. Set appropriate environment variables
2. Ensure the database is properly configured
3. Build the frontend: `npm run build`
4. Serve the backend with a production ASGI server like uvicorn with gunicorn

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.