# Technical Research: Phase 2 - Todo Web Application

**Date**: 2026-01-06
**Feature**: Phase 2 Web Application
**Purpose**: Resolve technology choices and architectural decisions for implementation

---

## Research Summary

This document captures technical research and decisions made during planning for Phase 2. All choices align with the constitutional requirements for monorepo structure, API-first development, TDD, type safety, and Phase 2 scope boundaries.

---

## 1. Backend Technology Stack

### Decision: Python 3.11+ with FastAPI 0.104+

**Rationale**:
- **Constitutional Alignment**: Constitution explicitly lists FastAPI as Phase 2 authority
- **Type Safety**: FastAPI + Pydantic provides runtime type validation required by constitution
- **API-First**: FastAPI's automatic OpenAPI documentation generation supports constitutional requirement for API documentation
- **Performance**: Async/await support meets <200ms response time requirement (NFR-001)
- **Developer Experience**: Automatic request/response validation reduces validation boilerplate

**Alternatives Considered**:
-  **Flask**: Simpler but lacks built-in type validation and OpenAPI generation. Would require additional libraries (Flask-RESTful, marshmallow, flasgger) increasing complexity.
- **Django REST Framework**: More opinionated with ORM coupling. Heavier framework than needed for simple CRUD API.
- **Node.js (Express/NestJS)**: Different language choice, but constitution specifically mentions Python for Phase 1 architecture reference.

**Best Practices**:
- Use FastAPI dependency injection for database sessions
- Leverage Pydantic models for request/response validation
- Enable automatic OpenAPI documentation at `/docs` endpoint
- Use async route handlers for database I/O operations

---

## 2. Database Layer

### Decision: SQLModel 0.0.14+ for ORM, PostgreSQL 15+ for production, SQLite for testing

**Rationale**:
- **Constitutional Requirement**: Constitution Section 7.VI explicitly requires SQLModel for all database operations
- **Type Safety**: SQLModel combines SQLAlchemy + Pydantic for type-safe database models (constitutional requirement Section 7.IV)
- **Database Integrity**: Native support for foreign keys, cascade deletes, migrations (constitutional requirement Section 7.VI)
- **Testing**: SQLite for fast in-memory testing as specified in constitution tech stack
- **Production**: PostgreSQL for durability, ACID compliance, timestamp support

**Alternatives Considered**:
- **SQLAlchemy Core**: Lower-level, requires more boilerplate. SQLModel provides simpler API while maintaining power.
- **Raw SQL**: Violates constitutional requirement "No raw SQL queries except for complex operations"
- **MongoDB/NoSQL**: Todo entity is clearly relational (simple schema, ACID requirements). NoSQL adds unnecessary complexity.

**Best Practices**:
- Define all models with full type annotations
- Use relationships for data integrity (task foreign keys if users added later)
- Enable automatic timestamps with `sa_column_kwargs={"server_default": func.now()}`
- Use Alembic for database migrations (versioned, reversible per constitution)

---

## 3. Database Migration Strategy

### Decision: Alembic 1.13+ for schema migrations

**Rationale**:
- **Constitutional Requirement**: "Database migrations MUST be versioned and reversible" (Section 7.VI)
- **SQLModel Integration**: Alembic is the standard migration tool for SQLAlchemy/SQLModel
- **Version Control**: Migration files committed to git provide schema history
- **Rollback Capability**: Supports downgrade for reversibility

**Best Practices**:
- Auto-generate migrations from SQLModel changes: `alembic revision --autogenerate`
- Manual review of generated migrations before applying
- Include both upgrade and downgrade operations
- Test migrations in CI pipeline before deploying

---

## 4. Input Validation Strategy

### Decision: Pydantic v2 for request/response schemas

**Rationale**:
- **Constitutional Requirement**: Constitution Section 6 (Phase 2 Authority) explicitly lists Pydantic for validation
- **Type Safety**: Pydantic enforces strong typing at runtime (constitutional requirement Section 7.IV)
- **Integration**: FastAPI natively uses Pydantic models for automatic validation
- **Error Messages**: Pydantic generates user-friendly validation errors matching spec requirement (FR-014)

**Validation Rules** (from spec):
- Title: Required, non-empty after trimming, max 500 characters
- Description: Optional, max 5000 characters
- Completed: Boolean, defaults to false
- ID: Integer, must exist for updates/deletes

**Implementation Pattern**:
```python
from pydantic import BaseModel, Field, validator

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=500)
    description: str | None = Field(None, max_length=5000)

    @validator('title')
    def title_not_whitespace(cls, v):
        if not v or not v.strip():
            raise ValueError('Title cannot be empty or whitespace')
        return v.strip()

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=500)
    description: str | None = Field(None, max_length=5000)
    completed: bool | None = None
```

---

## 5. Testing Framework

### Decision: pytest 8.0+ with pytest-asyncio for backend testing

**Rationale**:
- **Constitutional Requirement**: Constitution tech stack explicitly lists pytest for backend
- **TDD Support**: pytest fixtures enable Red-Green-Refactor cycle (constitutional requirement Section 7.III)
- **Async Support**: pytest-asyncio handles FastAPI async route handlers
- **Coverage**: pytest-cov plugin tracks 80% backend coverage requirement
- **Database Testing**: Fixtures can create/teardown test database with automatic rollback

**Test Structure** (per constitution):
- **Unit Tests**: Business logic in services (if service layer added)
- **Integration Tests**: API endpoints with actual database
- **Contract Tests**: Validate API response schemas match OpenAPI spec

**Best Practices**:
- Use pytest fixtures for test database setup/teardown
- Test database uses SQLite in-memory for speed
- Each test runs in transaction that rolls back (no test pollution)
- Use TestClient from fastapi.testclient for API integration tests

---

## 6. Error Handling Strategy

### Decision: FastAPI exception handlers with structured error responses

**Rationale**:
- **Spec Requirement**: API Specification Summary defines consistent error response format
- **Constitutional Requirement**: Section 7.VII requires "HTTP error responses MUST include error codes and user-friendly messages"
- **FastAPI Support**: Exception handlers globally catch and format errors

**Error Response Format** (from spec):
```json
{
  "error": {
    "code": "VALIDATION_ERROR" | "NOT_FOUND" | "SERVER_ERROR",
    "message": "Human-readable error description",
    "details": {
      "field": "Additional context if applicable"
    }
  }
}
```

**HTTP Status Code Mapping** (from spec FR-009):
- 200/201: Success
- 400: Validation errors (bad request)
- 404: Resource not found
- 500: Server errors (database failures, etc.)

**Implementation Pattern**:
```python
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

class TaskNotFoundError(Exception):
    pass

@app.exception_handler(TaskNotFoundError)
async def task_not_found_handler(request: Request, exc: TaskNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "error": {
                "code": "NOT_FOUND",
                "message": str(exc),
                "details": {}
            }
        }
    )
```

---

## 7. Logging Strategy

### Decision: Python logging module with structured JSON logs

**Rationale**:
- **Constitutional Requirement**: Section 7.VII requires "Structured logging with log levels (DEBUG, INFO, WARNING, ERROR)"
- **Constitutional Requirement**: "All exceptions MUST be caught and logged with context"
- **Spec Requirement**: NFR-003 requires logging errors with stack trace, request details
- **Production Ready**: JSON logs can be ingested by log aggregators (ELK, CloudWatch, etc.)

**Log Levels**:
- DEBUG: Detailed diagnostic information
- INFO: General informational messages (request received, task created)
- WARNING: Something unexpected but handled (e.g., empty task list requested)
- ERROR: Error that prevents operation (database connection failed, validation error)

**Best Practices**:
- Include request ID in all logs for traceability
- Log all exceptions with stack traces
- Avoid logging sensitive data (if auth added in future)
- Use context managers to log request/response for debugging

---

## 8. API Versioning Strategy

### Decision: URL path versioning (/api/v1/...)

**Rationale**:
- **Constitutional Requirement**: Section 7.II requires "API endpoints MUST be versioned (e.g., `/api/v1/...`)"
- **Spec Requirement**: NFR-004 requires "API endpoints MUST be versioned to support future API changes"
- **Simplicity**: URL versioning is most explicit and client-friendly
- **Future-Proof**: Allows Phase 3/4 to introduce breaking changes without affecting Phase 2 clients

**Alternatives Considered**:
- **Header Versioning** (Accept: application/vnd.api+json; version=1): More RESTful but harder for clients to discover
- **Query Parameter** (/api/tasks?version=1): Can conflict with other query params like filtering

**Implementation**:
- All endpoints under `/api/v1/` prefix
- Future breaking changes go to `/api/v2/`
- Non-breaking changes can be added to `/api/v1/` (new optional fields)

---

## 9. CORS Configuration

### Decision: FastAPI CORSMiddleware with restrictive origins

**Rationale**:
- **Constitutional Requirement**: Section 7.V requires "CORS MUST be configured to allow only frontend origin"
- **Spec Requirement**: Spec states "Backend enforces all business rules (frontend is thin client)"
- **Security**: Prevent cross-origin attacks from malicious sites

**Configuration**:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend origin
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["*"],
)
```

**Best Practices**:
- Development: Allow localhost origins for frontend dev server
- Production: Allow only production frontend domain (set via environment variable)
- No wildcard origins (*) - security violation

---

## 10. Project Structure Decision

### Decision: Monorepo with backend/ and frontend/ directories

**Rationale**:
- **Constitutional Requirement**: Section 7.I mandates "monorepo structure with separate `backend/` and `frontend/` directories"
- **Separation of Concerns**: No cross-directory imports allowed per constitution
- **Independent Dependencies**: Each directory has own package.json/requirements.txt
- **Atomic Commits**: Single repo allows coordinated backend+frontend changes

**Structure**:
```
todo-app/
├── backend/
│   ├── src/
│   │   ├── main.py           # FastAPI app entry point
│   │   ├── api/              # Route handlers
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
│   └── .env.example          # Environment variables template
├── frontend/                 # Phase 2 frontend (Next.js)
│   ├── src/
│   ├── package.json
│   └── .env.example
├── specs/                    # Feature specifications
└── .specify/                 # Spec-Kit Plus templates
```

**Rationale for Backend Subdirectories**:
- **api/**: Route handlers separated by API version
- **models/**: SQLModel classes (database layer)
- **schemas/**: Pydantic classes (API layer) - separate from models to avoid circular dependencies
- **tests/**: Integration tests for endpoints, unit tests for business logic

---

## 11. Frontend Technology Stack (Brief Overview)

### Decision: Next.js 14+ with TypeScript 5.0+

**Rationale**:
- **Constitutional Requirement**: Section 6 (Phase 2 Authority) lists "Frontend implementation (Next.js + React)"
- **Type Safety**: TypeScript strict mode enforces type safety (constitutional requirement)
- **API Client**: Fetch API or axios for calling backend REST endpoints
- **Testing**: Vitest + React Testing Library per constitution

**Note**: Frontend detailed planning deferred to frontend-specific planning session. Phase 2 focuses on backend API correctness first (API-First Development principle).

---

## 12. Development Workflow

### Decision: Backend-first development with API contracts as interface

**Rationale**:
- **Constitutional Requirement**: Section 7.II "API-First Development - All features MUST be implemented as API endpoints first, before frontend implementation"
- **Spec Requirement**: Section 5 "Backend: FastAPI (single source of truth)"
- **Parallel Development**: Once API contracts defined, frontend can develop against mocked API

**Development Order**:
1. Define API contracts (OpenAPI spec) - **Phase 1 of /sp.plan**
2. Implement backend with TDD (Red-Green-Refactor)
3. Deploy backend to development environment
4. Frontend develops against real backend API
5. Integration testing with both components

---

## 13. Environment Configuration

### Decision: Python-decouple for environment variables

**Rationale**:
- **Constitutional Requirement**: Section 7.I "Environment variables MUST be managed separately per directory"
- **12-Factor App**: Configuration via environment variables
- **Type Safety**: python-decouple provides type casting (int, bool) and validation

**Configuration Variables**:
```bash
# backend/.env
DATABASE_URL=postgresql://user:pass@localhost:5432/todo_db
DATABASE_URL_TEST=sqlite:///:memory:
LOG_LEVEL=INFO
CORS_ORIGINS=http://localhost:3000
API_VERSION=v1
```

**Best Practices**:
- Never commit `.env` to git (add to .gitignore)
- Commit `.env.example` with placeholder values
- Fail fast if required environment variables missing

---

## 14. OpenAPI Documentation

### Decision: Auto-generated OpenAPI docs at /docs endpoint

**Rationale**:
- **Constitutional Requirement**: Section 7.II "All endpoints MUST include OpenAPI/Swagger documentation"
- **FastAPI Feature**: Automatic OpenAPI generation from Pydantic models
- **Developer Experience**: Interactive API documentation for testing

**Configuration**:
```python
app = FastAPI(
    title="Todo API",
    description="Phase 2 Todo Web Application REST API",
    version="1.0.0",
    docs_url="/api/v1/docs",      # Swagger UI
    redoc_url="/api/v1/redoc",    # ReDoc UI
    openapi_url="/api/v1/openapi.json"
)
```

**Benefits**:
- Frontend developers can explore API interactively
- Contract testing can validate responses against OpenAPI schema
- API clients can be auto-generated from OpenAPI spec

---

## 15. Performance Considerations

### Decision: Async database queries with connection pooling

**Rationale**:
- **Spec Requirement**: NFR-001 requires "API responses MUST return within 200ms for 95th percentile"
- **Spec Requirement**: SC-008 requires "System supports at least 100 tasks per user without performance degradation"
- **Constitutional Requirement**: Section 11 "Database queries MUST use indexes for foreign keys"

**Optimization Strategies**:
- Use async SQLAlchemy for non-blocking database I/O
- Connection pooling (10-20 connections) to reuse database connections
- Index on task.id (primary key, automatic)
- Order by created_at DESC for task list (add index if performance issue)

**Note**: Advanced performance optimization (caching, query optimization) is Phase 4 concern per constitution. Phase 2 focuses on correctness.

---

## 16. Security Considerations (Phase 2 Scope)

### Decision: Input validation only (no authentication in Phase 2)

**Rationale**:
- **Spec Assumption #1**: "Single-user system in Phase 2: No authentication/authorization required"
- **Constitutional Requirement**: Section 10 lists authentication security but notes Phase 2 has no auth
- **Phase 3 Feature**: Multi-user auth is deferred to Phase 3

**Phase 2 Security Measures**:
- Input validation prevents injection attacks (Pydantic validation)
- SQL injection prevention (SQLModel parameterized queries)
- CORS restrictions prevent unauthorized origins
- Error messages don't leak sensitive data (generic 500 errors)

**Phase 3 Additions** (out of scope for Phase 2):
- Better Auth for frontend
- JWT token verification on backend
- User isolation at database query level

---

## Research Completion Summary

All technology choices resolved. No NEEDS CLARIFICATION markers remain.

**Key Decisions**:
1. **Backend**: Python 3.11+ + FastAPI 0.104+ + SQLModel 0.0.14+
2. **Database**: PostgreSQL 15+ (prod), SQLite (test)
3. **Validation**: Pydantic v2 for request/response schemas
4. **Testing**: pytest 8.0+ with pytest-asyncio
5. **Migrations**: Alembic 1.13+ for versioned schema changes
6. **Error Handling**: Structured JSON error responses
7. **Logging**: Python logging with JSON format
8. **API Versioning**: URL path `/api/v1/...`
9. **CORS**: FastAPI CORSMiddleware with restrictive origins
10. **Structure**: Monorepo with backend/ and frontend/ separation

**Constitutional Compliance**: All decisions align with constitution requirements for monorepo structure, API-first development, type safety, TDD, and Phase 2 scope boundaries.

**Next Phase**: Phase 1 - Data Model and API Contract Design
