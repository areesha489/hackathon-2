# Database Configuration Guide

This guide explains how to configure the database for the Todo application with different environments.

## Production: PostgreSQL with Neon

To use PostgreSQL with Neon (recommended for production):

1. Sign up for a [Neon account](https://neon.tech)
2. Create a new project in Neon
3. Copy your connection string from the Neon dashboard
4. Update your `.env` file in the backend directory:

```bash
# Database configuration for PostgreSQL Neon
DATABASE_URL=postgresql+asyncpg://username:password@ep-xxx-neon-db.region.provider.neon.tech/todo_db?sslmode=require
```

## Development Options

### Option 1: Local PostgreSQL (Recommended for development)
Install PostgreSQL locally and update your `.env` file:

```bash
# For local testing with PostgreSQL
DATABASE_URL=postgresql+asyncpg://postgres:your_password@localhost/todo_dev
```

### Option 2: SQLite (Fallback for quick development)
Use SQLite for rapid development without needing to install PostgreSQL:

```bash
# For local testing with SQLite (fallback for development)
DATABASE_URL=sqlite+aiosqlite:///./todo_test.db
```

## Running Migrations

After setting up your database, run the migrations to create the required tables:

```bash
cd backend
alembic upgrade head
```

## Verification

To verify your database connection is working:

1. Start the backend server:
   ```bash
   cd backend
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

2. Check the logs for successful database connection

3. Test the health endpoint: `GET http://localhost:8000/health`

## Troubleshooting

- If you get connection errors, verify your database server is running
- For PostgreSQL, ensure the username, password, and database name are correct
- For Neon, ensure SSL mode is set to `require`
- Check that the database URL format matches: `postgresql+asyncpg://user:pass@host/dbname`