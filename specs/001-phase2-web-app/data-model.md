# Data Model: Phase 2 - Todo Web Application

**Date**: 2026-01-06
**Feature**: Phase 2 Web Application
**Purpose**: Define database schema and entity relationships

---

## Overview

This document defines the database schema for Phase 2 Todo Web Application. The data model supports all functional requirements from the specification while maintaining simplicity and Phase 2 scope boundaries.

**Technology**: SQLModel (SQLAlchemy + Pydantic)
**Database**: PostgreSQL 15+ (production), SQLite (testing)

---

## Entity: Task

### Purpose
Represents a single todo item that a user needs to complete. Core entity for all CRUD operations defined in user stories.

### Table Name
`tasks`

### Fields

| Field Name  | SQL Type         | Python Type | Nullable | Default     | Constraints          | Description                                    |
|-------------|------------------|-------------|----------|-------------|----------------------|------------------------------------------------|
| id          | INTEGER          | int         | NO       | AUTO        | PRIMARY KEY          | Unique task identifier, auto-incremented       |
| title       | VARCHAR(500)     | str         | NO       | -           | NOT NULL, LENGTH     | Task title, max 500 characters (FR-011)        |
| description | TEXT             | str \| None | YES      | NULL        | -                    | Optional task details, max 5000 chars (FR-012) |
| completed   | BOOLEAN          | bool        | NO       | FALSE       | NOT NULL, DEFAULT    | Task completion status, defaults false (FR-006)|
| created_at  | TIMESTAMP        | datetime    | NO       | NOW()       | NOT NULL, SERVER_DEFAULT | Timestamp when task created (FR-004)     |
| updated_at  | TIMESTAMP        | datetime    | NO       | NOW()       | NOT NULL, SERVER_DEFAULT, ON UPDATE | Timestamp when task last modified (FR-005) |

### Indexes

| Index Name         | Column(s)  | Type    | Purpose                                    |
|--------------------|------------|---------|--------------------------------------------|
| pk_tasks           | id         | PRIMARY | Unique identifier for task retrieval       |
| idx_tasks_completed| completed  | BTREE   | Filter tasks by completion status (US5)    |
| idx_tasks_created  | created_at | BTREE   | Order tasks by creation date (newest first)|

**Rationale for indexes**:
- **id**: Primary key index automatically created for fast lookups by ID (GET /tasks/{id})
- **completed**: Supports filtering by status (GET /tasks?completed=true/false) per US5
- **created_at**: Supports default ordering "newest first" per spec assumption #3

### Constraints

#### Primary Key
- **Constraint**: `PRIMARY KEY (id)`
- **Purpose**: Ensures each task has unique identifier
- **Implementation**: Auto-incrementing integer (PostgreSQL SERIAL, SQLite AUTOINCREMENT)

#### Not Null Constraints
- **title**: MUST have value (cannot be NULL or empty) per FR-002
- **completed**: MUST have boolean value (defaults to FALSE) per FR-006
- **created_at**: MUST be set on creation per FR-004
- **updated_at**: MUST be updated on modification per FR-005

#### Check Constraints
- **title_not_empty**: `CHECK (LENGTH(TRIM(title)) > 0)` - Prevents whitespace-only titles per edge case
- **title_length**: `CHECK (LENGTH(title) <= 500)` - Enforces max length per FR-011
- **description_length**: `CHECK (description IS NULL OR LENGTH(description) <= 5000)` - Enforces max length per FR-012

---

## SQLModel Implementation

### Task Model (models/task.py)

```python
from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel, Column, DateTime
from sqlalchemy.sql import func

class Task(SQLModel, table=True):
    """
    Task entity for todo items.

    Represents a single task with title, optional description, and completion status.
    Automatically tracks creation and modification timestamps.
    """

    __tablename__ = "tasks"

    # Primary key
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Unique task identifier"
    )

    # Core fields
    title: str = Field(
        max_length=500,
        min_length=1,
        description="Task title (required, max 500 characters)"
    )

    description: Optional[str] = Field(
        default=None,
        max_length=5000,
        description="Task description (optional, max 5000 characters)"
    )

    completed: bool = Field(
        default=False,
        description="Task completion status (defaults to false)"
    )

    # Timestamps (auto-managed)
    created_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            server_default=func.now(),
            nullable=False
        ),
        description="Timestamp when task was created"
    )

    updated_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            server_default=func.now(),
            onupdate=func.now(),
            nullable=False
        ),
        description="Timestamp when task was last updated"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "Buy groceries",
                "description": "Milk, eggs, bread",
                "completed": False,
                "created_at": "2026-01-06T12:00:00Z",
                "updated_at": "2026-01-06T12:00:00Z"
            }
        }
```

### Pydantic Schemas (schemas/task.py)

**Purpose**: Separate Pydantic models for API request/response validation (avoids circular dependencies, separates concerns)

```python
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, validator

# Request schemas (client → server)

class TaskCreate(BaseModel):
    """Schema for creating a new task (POST /tasks)"""
    title: str = Field(..., min_length=1, max_length=500, description="Task title")
    description: Optional[str] = Field(None, max_length=5000, description="Task description")

    @validator('title')
    def title_not_whitespace(cls, v):
        """Validate title is not empty or whitespace-only"""
        if not v or not v.strip():
            raise ValueError('Title cannot be empty or whitespace')
        return v.strip()

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries",
                "description": "Milk, eggs, bread"
            }
        }


class TaskUpdate(BaseModel):
    """Schema for updating an existing task (PUT /tasks/{id})"""
    title: Optional[str] = Field(None, min_length=1, max_length=500, description="Task title")
    description: Optional[str] = Field(None, max_length=5000, description="Task description")
    completed: Optional[bool] = Field(None, description="Task completion status")

    @validator('title')
    def title_not_whitespace(cls, v):
        """Validate title is not empty or whitespace-only (if provided)"""
        if v is not None and (not v or not v.strip()):
            raise ValueError('Title cannot be empty or whitespace')
        return v.strip() if v else v

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries (updated)",
                "description": "Milk, eggs, bread, cheese"
            }
        }


class TaskCompletionUpdate(BaseModel):
    """Schema for toggling task completion (PATCH /tasks/{id}/complete)"""
    completed: bool = Field(..., description="New completion status")

    class Config:
        json_schema_extra = {
            "example": {
                "completed": True
            }
        }


# Response schemas (server → client)

class TaskResponse(BaseModel):
    """Schema for task response (all read operations)"""
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Enable ORM mode for SQLModel conversion
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "Buy groceries",
                "description": "Milk, eggs, bread",
                "completed": False,
                "created_at": "2026-01-06T12:00:00Z",
                "updated_at": "2026-01-06T12:00:00Z"
            }
        }


class TaskListResponse(BaseModel):
    """Schema for task list response (GET /tasks)"""
    tasks: list[TaskResponse]
    total: int

    class Config:
        json_schema_extra = {
            "example": {
                "tasks": [
                    {
                        "id": 1,
                        "title": "Buy groceries",
                        "description": "Milk, eggs, bread",
                        "completed": False,
                        "created_at": "2026-01-06T12:00:00Z",
                        "updated_at": "2026-01-06T12:00:00Z"
                    }
                ],
                "total": 1
            }
        }
```

---

## Database Migrations

### Initial Migration (Alembic)

**Migration ID**: `001_create_tasks_table`
**Description**: Create tasks table with all fields, constraints, and indexes

```sql
-- Upgrade (forward migration)
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(500) NOT NULL CHECK (LENGTH(TRIM(title)) > 0),
    description TEXT CHECK (description IS NULL OR LENGTH(description) <= 5000),
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_created ON tasks(created_at DESC);

-- Trigger for updated_at auto-update (PostgreSQL)
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_tasks_updated_at
    BEFORE UPDATE ON tasks
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- Downgrade (reverse migration)
DROP TRIGGER IF EXISTS update_tasks_updated_at ON tasks;
DROP FUNCTION IF EXISTS update_updated_at_column();
DROP INDEX IF EXISTS idx_tasks_created;
DROP INDEX IF EXISTS idx_tasks_completed;
DROP TABLE IF EXISTS tasks;
```

---

## Validation Rules Summary

### Title Validation
- **Required**: Cannot be null
- **Not Empty**: Cannot be empty string or whitespace-only
- **Max Length**: 500 characters
- **Trimming**: Leading/trailing whitespace removed before storage
- **Error Code**: `VALIDATION_ERROR`
- **Error Message**: "Title cannot be empty or whitespace" OR "Title must be at most 500 characters"

### Description Validation
- **Optional**: Can be null
- **Max Length**: 5000 characters (if provided)
- **Error Code**: `VALIDATION_ERROR`
- **Error Message**: "Description must be at most 5000 characters"

### Completed Validation
- **Type**: Boolean (true/false)
- **Default**: false (for new tasks)
- **Required**: Must be boolean value (not null)

### ID Validation
- **Type**: Integer
- **Read-only**: Auto-generated on creation, immutable
- **Uniqueness**: Primary key constraint ensures uniqueness
- **Existence**: For updates/deletes, ID must exist in database
- **Error Code**: `NOT_FOUND` (if ID doesn't exist)
- **Error Message**: "Task with ID {id} not found"

---

## State Transitions

### Task Lifecycle

```
[CREATED] ---> [INCOMPLETE] ---> [COMPLETE] ---> [DELETED]
               (completed=false)  (completed=true)
                    ^                  |
                    |__________________|
                         (toggle)
```

**Valid Transitions**:
1. **Create**: null → INCOMPLETE (completed=false by default)
2. **Mark Complete**: INCOMPLETE → COMPLETE (completed=true)
3. **Mark Incomplete**: COMPLETE → INCOMPLETE (completed=false)
4. **Delete**: Any state → DELETED (hard delete, removed from database)

**Invalid Transitions**: None (all states are reachable from any state)

---

## Data Integrity Rules

### Referential Integrity
**Phase 2**: No foreign keys (single-user system, no relationships)
**Phase 3+**: If users added, tasks will have user_id foreign key with ON DELETE CASCADE

### Consistency Rules
1. **Title immutability during completion toggle**: When toggling completed status, title and description MUST NOT change
2. **Timestamp consistency**: updated_at MUST be >= created_at (enforced by trigger)
3. **Boolean invariant**: completed MUST be true or false (no null allowed)

### Concurrent Access
**Strategy**: Last Write Wins
- Multiple concurrent updates to same task will succeed
- updated_at timestamp reflects final write time
- No optimistic locking in Phase 2 (simplicity over consistency)
- Phase 4 can add version field for optimistic locking if needed

---

## Performance Considerations

### Query Patterns

**Pattern 1: List all tasks (US1)**
```sql
SELECT * FROM tasks ORDER BY created_at DESC;
```
**Index Used**: `idx_tasks_created` (optimized)

**Pattern 2: Filter by completion status (US5)**
```sql
SELECT * FROM tasks WHERE completed = false ORDER BY created_at DESC;
```
**Index Used**: `idx_tasks_completed` + `idx_tasks_created` (composite index may be added if slow)

**Pattern 3: Get task by ID (US1, US2, US3, US4)**
```sql
SELECT * FROM tasks WHERE id = ?;
```
**Index Used**: `pk_tasks` (primary key, fastest)

**Pattern 4: Update task (US2, US3)**
```sql
UPDATE tasks SET title = ?, updated_at = NOW() WHERE id = ?;
```
**Index Used**: `pk_tasks` (primary key)

**Pattern 5: Delete task (US4)**
```sql
DELETE FROM tasks WHERE id = ?;
```
**Index Used**: `pk_tasks` (primary key)

### Scalability
- **Current Scale**: Supports 100+ tasks per user (spec SC-008)
- **Expected Load**: Single-user Phase 2 = low load
- **Bottlenecks**: None anticipated at Phase 2 scale
- **Phase 4 Optimizations**: Pagination, caching, read replicas (out of scope for Phase 2)

---

## Testing Strategy

### Database Test Fixtures

```python
import pytest
from sqlmodel import create_engine, Session, SQLModel
from src.models.task import Task

@pytest.fixture
def test_db():
    """Create in-memory SQLite database for testing"""
    engine = create_engine("sqlite:///:memory:")
    SQLModel.metadata.create_all(engine)
    yield engine
    SQLModel.metadata.drop_all(engine)

@pytest.fixture
def test_session(test_db):
    """Create database session for tests"""
    with Session(test_db) as session:
        yield session
        session.rollback()  # Rollback after each test

@pytest.fixture
def sample_task(test_session):
    """Create sample task for testing"""
    task = Task(
        title="Test Task",
        description="Test Description",
        completed=False
    )
    test_session.add(task)
    test_session.commit()
    test_session.refresh(task)
    return task
```

### Data Model Tests

**Test Categories**:
1. **Field Validation Tests**: Title length, description length, whitespace handling
2. **Default Value Tests**: completed=false, timestamps auto-generated
3. **Constraint Tests**: NOT NULL violations, check constraint violations
4. **CRUD Operation Tests**: Create, read, update, delete operations
5. **Timestamp Tests**: created_at immutable, updated_at auto-updates
6. **Index Performance Tests**: Query performance with indexes

---

## Data Model Compliance Summary

### Specification Requirements Met

✅ **FR-003**: All tasks persisted in database (PostgreSQL/SQLite)
✅ **FR-004**: created_at automatically set on creation
✅ **FR-005**: updated_at automatically updated on modification
✅ **FR-006**: completed defaults to false
✅ **FR-007**: Unique sequential integer IDs (auto-increment)
✅ **FR-011**: Title max 500 characters enforced
✅ **FR-012**: Description max 5000 characters enforced
✅ **FR-013**: UTF-8 text support (PostgreSQL/SQLite default)

### Constitutional Requirements Met

✅ **Section 7.IV (Type Safety)**: SQLModel provides full type annotations
✅ **Section 7.VI (Database Integrity)**: Primary keys, constraints, referential integrity ready for Phase 3
✅ **Section 7.VI (Migrations)**: Alembic migrations versioned and reversible
✅ **Section 11 (Performance)**: Indexes on foreign keys and frequently queried columns

---

## Summary

The Task entity data model is complete and ready for implementation. All fields, constraints, indexes, and validation rules align with specification requirements and constitutional principles.

**Next Step**: Generate API contracts defining endpoints, request/response formats, and error handling.
