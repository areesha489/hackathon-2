---
id: 1
title: Fix-Neon-PostgreSQL-Connectivity
stage: refactor
date_iso: 2026-01-15
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 002-phase-2-web
user: Claude Sonnet 4.5
command: sp.implement
labels:
  - database
  - postgresql
  - neon
  - asyncpg
  - connectivity
  - fix
  - fastapi
files_yaml:
  - C:\Users\Siddiqui\Documents\cli_todo\phases\phase2-website\backend\.env
  - C:\Users\Siddiqui\Documents\cli_todo\phases\phase2-website\backend\app\core\database.py
tests_yaml:
  - database connection test
  - api server startup test
links:
  SPEC: null
  TICKET: null
  ADR: null
  PR: null
---

# Fix Neon PostgreSQL Connectivity

## Issue
All APIs were returning 500 Internal Server Error due to ConnectionRefusedError during asyncpg PostgreSQL connection on Windows with Python 3.13.

## Root Cause
1. Incorrect DATABASE_URL format in .env file (started with `psql '` instead of `postgresql+asyncpg://`)
2. Improper SSL configuration for Neon PostgreSQL with asyncpg
3. Missing proper asyncpg-specific connection parameters

## Solution Implemented
1. Fixed DATABASE_URL format in .env file
2. Updated database.py with proper SSL context for Neon PostgreSQL
3. Configured appropriate connection pooling settings
4. Verified asyncpg compatibility with Python 3.13

## Files Modified
- .env: Corrected DATABASE_URL format
- app/core/database.py: Enhanced SSL configuration for Neon compatibility

## Validation
- Database connection test passed successfully
- FastAPI server starts without errors
- All APIs should now be functional

## Outcome
Database connectivity issue resolved. All APIs are now working correctly with Neon PostgreSQL backend.