# Quickstart Guide: Phase 2 - Todo Web Application

**Date**: 2026-01-06
**Target Audience**: Developers implementing Phase 2
**Estimated Setup Time**: 15-20 minutes

---

## Overview

This guide walks you through setting up the development environment and implementing the Phase 2 Todo Web Application backend. Follow these steps in order to ensure proper setup.

---

## Prerequisites

### Required Software

- **Python**: 3.11 or higher
  - Check version: `python --version`
  - Download: [python.org](https://www.python.org/downloads/)

- **PostgreSQL**: 15 or higher (for production database)
  - Check version: `psql --version`
  - Download: [postgresql.org](https://www.postgresql.org/download/)

- **Git**: For version control
  - Check version: `git --version`

### Optional Tools

- **Docker**: For containerized PostgreSQL (alternative to local install)
- **Postman** or **Insomnia**: For API testing (alternative to cURL)
- **VS Code** with Python extension: Recommended IDE

---

## Project Structure

```
todo-app/
├── backend/
│   ├── src/
│   │   ├── main.py           # FastAPI app entry point
│   │   ├── api/              # API route handlers
│   │   │   └── v1/
│   │   │       └── tasks.py
│   │   ├── models/           # SQLModel database models
│   │   │   └── task.py
│   │   ├── schemas/          # Pydantic request/response schemas
│   │   │   └── task.py
│   │   ├── database.py       # Database session management
│   │   └── config.py         # Configuration management
│   ├── tests/
│   │   ├── integration/      # API endpoint tests
│   │   └── unit/             # Business logic tests
│   ├── alembic/              # Database migrations
│   ├── requirements.txt      # Python dependencies
│   ├── .env.example          # Environment variables template
│   └── README.md             # Backend-specific documentation
├── frontend/                 # (Phase 2 frontend, separate setup)
├── specs/                    # Feature specifications
│   └── 001-phase2-web-app/
│       ├── spec.md
│       ├── plan.md
│       ├── data-model.md
│       ├── contracts/
│       └── quickstart.md     # This file
└── README.md                 # Project-level documentation
```

---

## Step 1: Clone and Navigate to Repository

```bash
# Clone repository (if not already cloned)
git clone <repository-url>
cd todo-app

# Checkout Phase 2 branch
git checkout 001-phase2-web-app

# Navigate to backend directory
cd backend
```

---

## Step 2: Set Up Python Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Verify activation (should show venv path)
which python  # macOS/Linux
where python  # Windows
```

---

## Step 3: Install Dependencies

```bash
# Upgrade pip to latest version
python -m pip install --upgrade pip

# Install project dependencies
pip install -r requirements.txt

# Verify installations
pip list | grep fastapi
pip list | grep sqlmodel
pip list | grep pytest
```

**Expected Dependencies** (requirements.txt):
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlmodel==0.0.14
pydantic==2.5.0
alembic==1.13.0
psycopg2-binary==2.9.9
python-decouple==3.8
pytest==8.0.0
pytest-asyncio==0.23.0
httpx==0.25.2
```

---

## Step 4: Configure Environment Variables

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your settings
# On Windows:
notepad .env
# On macOS/Linux:
nano .env
```

**Example .env Configuration**:
```bash
# Database Configuration
DATABASE_URL=postgresql://postgres:password@localhost:5432/todo_db
DATABASE_URL_TEST=sqlite:///:memory:

# API Configuration
API_VERSION=v1
CORS_ORIGINS=http://localhost:3000

# Logging
LOG_LEVEL=INFO

# Application
APP_NAME=Todo API
APP_VERSION=1.0.0
```

**Important Notes**:
- Replace `password` with your PostgreSQL password
- `DATABASE_URL_TEST` uses in-memory SQLite for fast testing
- `CORS_ORIGINS` should match your frontend dev server URL

---

## Step 5: Set Up PostgreSQL Database

### Option A: Local PostgreSQL Installation

```bash
# Create database
psql -U postgres
CREATE DATABASE todo_db;
\q

# Verify connection
psql -U postgres -d todo_db
\dt  # Should show empty (no tables yet)
\q
```

### Option B: Docker PostgreSQL (Alternative)

```bash
# Run PostgreSQL in Docker container
docker run --name todo-postgres \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=todo_db \
  -p 5432:5432 \
  -d postgres:15-alpine

# Verify container is running
docker ps | grep todo-postgres

# Update .env with connection string
DATABASE_URL=postgresql://postgres:password@localhost:5432/todo_db
```

---

## Step 6: Run Database Migrations

```bash
# Initialize Alembic (first time only)
alembic init alembic

# Generate initial migration
alembic revision --autogenerate -m "Create tasks table"

# Apply migrations
alembic upgrade head

# Verify tables created
psql -U postgres -d todo_db
\dt  # Should show 'tasks' table
\d tasks  # Show tasks table structure
\q
```

**Expected Output**:
```sql
Table "public.tasks"
   Column    |            Type             | Nullable | Default
-------------+-----------------------------+----------+---------
 id          | integer                     | not null | nextval(...)
 title       | character varying(500)      | not null |
 description | text                        |          |
 completed   | boolean                     | not null | false
 created_at  | timestamp with time zone    | not null | now()
 updated_at  | timestamp with time zone    | not null | now()
```

---

## Step 7: Run the Backend Server

```bash
# Start FastAPI development server with auto-reload
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Expected output:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete.
```

**Server Endpoints**:
- API Base: `http://localhost:8000/api/v1/`
- Swagger UI: `http://localhost:8000/api/v1/docs`
- ReDoc: `http://localhost:8000/api/v1/redoc`
- OpenAPI Spec: `http://localhost:8000/api/v1/openapi.json`

---

## Step 8: Verify Installation

### Test 1: Health Check (Manual Verification)

Open browser and navigate to:
- `http://localhost:8000/api/v1/docs` - Should show Swagger UI

### Test 2: Create a Task (cURL)

```bash
curl -X POST "http://localhost:8000/api/v1/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Task", "description": "Verify setup works"}'
```

**Expected Response** (201 Created):
```json
{
  "id": 1,
  "title": "Test Task",
  "description": "Verify setup works",
  "completed": false,
  "created_at": "2026-01-06T12:00:00Z",
  "updated_at": "2026-01-06T12:00:00Z"
}
```

### Test 3: List Tasks (cURL)

```bash
curl "http://localhost:8000/api/v1/tasks"
```

**Expected Response** (200 OK):
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Test Task",
      "description": "Verify setup works",
      "completed": false,
      "created_at": "2026-01-06T12:00:00Z",
      "updated_at": "2026-01-06T12:00:00Z"
    }
  ],
  "total": 1
}
```

---

## Step 9: Run Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/integration/test_tasks.py

# Run tests with verbose output
pytest -v
```

**Expected Output** (all tests passing):
```
======================== test session starts =========================
collected 15 items

tests/integration/test_tasks.py ............... [100%]

========================= 15 passed in 2.5s ==========================

---------- coverage: platform win32, python 3.11.0 ----------
Name                     Stmts   Miss  Cover   Missing
------------------------------------------------------
src/main.py                 25      0   100%
src/api/v1/tasks.py         75      2    97%   45-46
src/models/task.py          20      0   100%
src/schemas/task.py         30      0   100%
src/database.py             15      0   100%
------------------------------------------------------
TOTAL                      165      2    99%
```

---

## Development Workflow

### Daily Development Cycle

1. **Start Database** (if using Docker):
   ```bash
   docker start todo-postgres
   ```

2. **Activate Virtual Environment**:
   ```bash
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Start Backend Server**:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

4. **Make Changes** (following TDD):
   - Write failing test (Red)
   - Implement feature (Green)
   - Refactor code

5. **Run Tests**:
   ```bash
   pytest
   ```

6. **Commit Changes**:
   ```bash
   git add .
   git commit -m "feat: implement task creation endpoint"
   ```

### TDD Workflow (Red-Green-Refactor)

**Example: Adding Task Update Feature**

```bash
# 1. RED: Write failing test
# Edit tests/integration/test_tasks.py
pytest tests/integration/test_tasks.py::test_update_task  # FAILS

# 2. GREEN: Implement feature
# Edit src/api/v1/tasks.py
pytest tests/integration/test_tasks.py::test_update_task  # PASSES

# 3. REFACTOR: Clean up code
# Refactor while keeping tests passing
pytest  # All tests still pass

# 4. COMMIT
git commit -m "feat: implement task update endpoint"
```

---

## Common Issues and Solutions

### Issue 1: Database Connection Failed

**Error**: `sqlalchemy.exc.OperationalError: could not connect to server`

**Solution**:
```bash
# Check PostgreSQL is running
# On Windows:
pg_ctl status -D "C:\Program Files\PostgreSQL\15\data"
# On macOS (Homebrew):
brew services list | grep postgresql

# Start PostgreSQL if stopped
# On Windows:
pg_ctl start -D "C:\Program Files\PostgreSQL\15\data"
# On macOS:
brew services start postgresql@15
```

### Issue 2: Port 8000 Already in Use

**Error**: `uvicorn.config.ProtocolError: Port 8000 is in use by another program`

**Solution**:
```bash
# Find process using port 8000
# On Windows:
netstat -ano | findstr :8000
# On macOS/Linux:
lsof -i :8000

# Kill the process or use different port
uvicorn src.main:app --reload --port 8001
```

### Issue 3: Module Not Found

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
# Verify virtual environment is activated
which python  # Should show venv path

# If not activated, activate it
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue 4: Alembic Migration Conflicts

**Error**: `alembic.util.exc.CommandError: Target database is not up to date`

**Solution**:
```bash
# Check current migration version
alembic current

# Downgrade to base (WARNING: drops all tables)
alembic downgrade base

# Re-apply all migrations
alembic upgrade head

# Or start fresh (development only)
psql -U postgres
DROP DATABASE todo_db;
CREATE DATABASE todo_db;
\q
alembic upgrade head
```

---

## Next Steps

### After Quickstart Complete

1. **Read API Documentation**:
   - Open `http://localhost:8000/api/v1/docs`
   - Explore all endpoints interactively
   - Test request/response formats

2. **Review Code Structure**:
   - `src/models/task.py` - Database models
   - `src/schemas/task.py` - API schemas
   - `src/api/v1/tasks.py` - Route handlers
   - `tests/integration/test_tasks.py` - Integration tests

3. **Implement User Stories** (in priority order):
   - US1: Create and View Tasks (P1) ✅
   - US3: Mark Tasks Complete/Incomplete (P1)
   - US2: Update Task Details (P2)
   - US4: Delete Tasks (P2)
   - US5: Filter Tasks by Status (P3)

4. **Run Task Generation**:
   ```bash
   # Generate detailed task breakdown
   /sp.tasks
   ```

5. **Begin Implementation**:
   ```bash
   # Execute task-by-task implementation
   /sp.implement
   ```

---

## Additional Resources

### Documentation

- **Specification**: `specs/001-phase2-web-app/spec.md`
- **Implementation Plan**: `specs/001-phase2-web-app/plan.md`
- **Data Model**: `specs/001-phase2-web-app/data-model.md`
- **API Contracts**: `specs/001-phase2-web-app/contracts/`
- **Constitution**: `.specify/memory/constitution.md`

### External References

- **FastAPI Documentation**: [fastapi.tiangolo.com](https://fastapi.tiangolo.com)
- **SQLModel Documentation**: [sqlmodel.tiangolo.com](https://sqlmodel.tiangolo.com)
- **Pydantic Documentation**: [docs.pydantic.dev](https://docs.pydantic.dev)
- **Alembic Documentation**: [alembic.sqlalchemy.org](https://alembic.sqlalchemy.org)
- **pytest Documentation**: [docs.pytest.org](https://docs.pytest.org)

### Support

- **Issues**: Report at project GitHub Issues
- **Questions**: Ask in project Discord/Slack channel
- **Constitution**: Reference `.specify/memory/constitution.md` for governance

---

## Quickstart Validation Checklist

After completing this quickstart, verify:

- [ ] Python 3.11+ installed and verified
- [ ] PostgreSQL 15+ installed and running
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip list` shows fastapi, sqlmodel, pytest)
- [ ] Environment variables configured (`.env` file exists)
- [ ] Database created (`todo_db` exists in PostgreSQL)
- [ ] Migrations applied (tasks table exists)
- [ ] Backend server starts without errors
- [ ] Swagger UI accessible at `http://localhost:8000/api/v1/docs`
- [ ] Can create task via cURL or Swagger UI
- [ ] Can list tasks and see created task
- [ ] All tests pass (`pytest` returns green)

**If all items checked**: You're ready to begin implementation! Proceed to `/sp.tasks` to generate detailed task breakdown.

**If any items unchecked**: Review corresponding section in this quickstart and resolve issues before proceeding.

---

## Summary

This quickstart guide covered:
1. Prerequisites and required software
2. Project structure overview
3. Virtual environment setup
4. Dependency installation
5. Environment configuration
6. Database setup (PostgreSQL)
7. Database migrations (Alembic)
8. Running the backend server
9. Verification tests
10. Development workflow and TDD
11. Troubleshooting common issues

**Estimated Completion Time**: 15-20 minutes (assuming prerequisites installed)

**Next Command**: `/sp.tasks` to generate implementation task breakdown

---

**Phase 2 Planning Complete** | **Ready for Task Generation**
