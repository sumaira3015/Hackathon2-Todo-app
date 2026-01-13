# Implementation Plan: Phase 2 - Todo Web Application

**Branch**: `001-phase2-web-app` | **Date**: 2026-01-06 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-phase2-web-app/spec.md`

---

## Summary

Phase 2 transforms the Phase 1 console-based Todo application into a multi-user, backend-driven web application with REST APIs, database persistence, and validation. The system exposes 7 REST API endpoints for complete CRUD functionality on tasks, supporting creation, viewing, updating, deletion, and completion status management. Tasks are persisted in PostgreSQL with automatic timestamp management, validated using Pydantic schemas, and served via FastAPI with automatic OpenAPI documentation.

**Technical Approach** (from research):
- **Backend**: Python 3.11+ with FastAPI 0.104+ for async REST APIs
- **Database**: SQLModel 0.0.14+ ORM with PostgreSQL 15+ (prod) and SQLite (test)
- **Validation**: Pydantic v2 for request/response schemas with automatic validation
- **Testing**: pytest 8.0+ with pytest-asyncio for TDD workflow
- **Architecture**: Monorepo with backend/ and frontend/ separation (API-first development)

---

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: FastAPI 0.104+, SQLModel 0.0.14+, Pydantic v2, Uvicorn
**Storage**: PostgreSQL 15+ (production), SQLite (in-memory testing)
**Testing**: pytest 8.0+ with pytest-asyncio, httpx for API testing
**Target Platform**: Linux/Windows/macOS server (cross-platform)
**Project Type**: Web application (monorepo with backend/ and frontend/ directories)
**Performance Goals**: API responses < 200ms (95th percentile), support 100+ tasks without degradation
**Constraints**: Phase 2 scope boundaries (no AI, no Docker/K8s, no authentication), single-user system, constitutional alignment required
**Scale/Scope**: Single-user Phase 2 (low scale), 15 functional requirements, 5 user stories, 7 API endpoints

---

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Pre-Planning Gates (Before Phase 0)

✅ **Monorepo Structure** (Section 7.I):
- Plan defines separate backend/ and frontend/ directories
- No cross-directory imports specified
- Each directory will have independent dependencies
- STATUS: PASS

✅ **API-First Development** (Section 7.II):
- API endpoints designed before implementation
- OpenAPI documentation generated (contracts/openapi.yaml)
- API versioning via /api/v1/ prefix
- STATUS: PASS

✅ **Phase 2 Scope Compliance** (Section 6):
- No AI features included
- No Docker/Kubernetes in plan
- No authentication (single-user system per spec assumption #1)
- Backend API focus with frontend as thin client
- STATUS: PASS

✅ **Test-First Development** (Section 7.III):
- TDD workflow documented in research and quickstart
- pytest selected as testing framework
- Integration tests planned for all API endpoints
- 80% backend coverage target set
- STATUS: PASS

✅ **Type Safety** (Section 7.IV):
- SQLModel provides type-safe database models
- Pydantic provides type-safe request/response validation
- Full type annotations required in all code
- STATUS: PASS

✅ **Database Integrity** (Section 7.VI):
- SQLModel for all database operations
- Primary keys, foreign keys (for future user relations), constraints defined
- Alembic migrations versioned and reversible
- STATUS: PASS

✅ **Error Handling** (Section 7.VII):
- Structured error responses defined in API contracts
- HTTP status codes mapped correctly (400/404/500)
- Logging strategy defined (Python logging with JSON format)
- STATUS: PASS

### Post-Design Gates (After Phase 1)

✅ **Data Model Complete**:
- Task entity fully defined with 6 fields
- Validation rules specified (title length, description length)
- Timestamps auto-managed (created_at, updated_at)
- STATUS: PASS

✅ **API Contracts Complete**:
- OpenAPI 3.1.0 specification generated (contracts/openapi.yaml)
- All 7 endpoints documented with request/response schemas
- Error responses follow consistent format
- STATUS: PASS

✅ **Quickstart Complete**:
- Developer onboarding guide created
- Setup instructions for Python, PostgreSQL, dependencies
- Development workflow and TDD cycle documented
- Troubleshooting section included
- STATUS: PASS

**Overall Constitution Compliance**: ✅ **ALL GATES PASS**

---

## Project Structure

### Documentation (this feature)

```text
specs/001-phase2-web-app/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0: Technology research and decisions
├── data-model.md        # Phase 1: Database schema and entity definitions
├── quickstart.md        # Phase 1: Developer onboarding guide
├── contracts/           # Phase 1: API contracts
│   ├── openapi.yaml     # OpenAPI 3.1.0 specification
│   └── README.md        # Contract documentation and usage
├── checklists/          # Quality validation
│   └── requirements.md  # Specification quality checklist
└── tasks.md             # Phase 2: Task breakdown (/sp.tasks - NOT YET CREATED)
```

### Source Code (repository root)

```text
todo-app/
├── backend/
│   ├── src/
│   │   ├── main.py           # FastAPI app entry point, CORS, middleware
│   │   ├── config.py         # Environment configuration (DATABASE_URL, etc.)
│   │   ├── database.py       # Database session management, connection pooling
│   │   ├── models/           # SQLModel database models
│   │   │   └── task.py       # Task model with timestamps
│   │   ├── schemas/          # Pydantic request/response schemas
│   │   │   └── task.py       # TaskCreate, TaskUpdate, TaskResponse schemas
│   │   └── api/              # API route handlers
│   │       └── v1/
│   │           └── tasks.py  # Task CRUD endpoints
│   ├── tests/
│   │   ├── conftest.py       # pytest fixtures (test database, sessions)
│   │   ├── integration/      # API endpoint tests with real database
│   │   │   └── test_tasks.py # Integration tests for all 7 endpoints
│   │   └── unit/             # Business logic unit tests (if services added)
│   ├── alembic/              # Database migrations
│   │   ├── versions/         # Migration scripts
│   │   └── env.py            # Alembic configuration
│   ├── requirements.txt      # Python dependencies
│   ├── .env.example          # Environment variables template
│   ├── .gitignore            # Git ignore rules
│   ├── pytest.ini            # pytest configuration
│   ├── alembic.ini           # Alembic configuration
│   └── README.md             # Backend-specific documentation
├── frontend/                 # Phase 2 frontend (Next.js)
│   ├── src/
│   │   ├── app/              # Next.js 14 App Router pages
│   │   ├── components/       # React components
│   │   └── lib/              # API client, utilities
│   ├── public/               # Static assets
│   ├── package.json          # Node dependencies
│   ├── tsconfig.json         # TypeScript configuration
│   ├── .env.example          # Frontend environment variables
│   └── README.md             # Frontend-specific documentation
├── specs/                    # Feature specifications (this directory)
├── .specify/                 # Spec-Kit Plus templates and scripts
├── history/                  # Prompt History Records (PHRs)
└── README.md                 # Project-level documentation
```

**Structure Decision**: Option 2 (Web application) selected due to:
1. Constitutional requirement for monorepo with backend/ and frontend/ separation
2. API-first development principle (backend implements first, frontend consumes)
3. Independent dependency management per directory
4. Clear separation of concerns (no cross-directory imports)

---

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

**STATUS**: No violations detected. All constitutional requirements met without exceptions.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A       | N/A        | N/A                                 |

**Justification**: N/A - All design decisions align with constitutional principles.

---

## Architecture Overview

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend (Next.js)                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  UI Components (React)                               │   │
│  │  - TaskList, TaskForm, TaskItem                      │   │
│  └─────────────────────────────────────────────────────┘   │
│                          ▲                                   │
│                          │ HTTP/JSON                         │
│                          ▼                                   │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  API Client (fetch/axios)                            │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           │
                           │ REST API (JSON)
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                     Backend (FastAPI)                        │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  API Layer (FastAPI Routes)                          │   │
│  │  - POST /api/v1/tasks (create)                       │   │
│  │  - GET /api/v1/tasks (list)                          │   │
│  │  - PUT /api/v1/tasks/{id} (update)                   │   │
│  │  - DELETE /api/v1/tasks/{id} (delete)                │   │
│  │  - PATCH /api/v1/tasks/{id}/complete                 │   │
│  └─────────────────────────────────────────────────────┘   │
│                          ▲                                   │
│                          │ Pydantic Validation              │
│                          ▼                                   │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Schemas (Pydantic Models)                           │   │
│  │  - TaskCreate, TaskUpdate, TaskResponse              │   │
│  └─────────────────────────────────────────────────────┘   │
│                          ▲                                   │
│                          │ ORM (SQLModel)                   │
│                          ▼                                   │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Models (SQLModel)                                    │   │
│  │  - Task (id, title, description, completed, timestamps)│   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           │
                           │ SQL Queries
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   Database (PostgreSQL)                      │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  tasks table                                          │   │
│  │  - id (PK), title, description, completed             │   │
│  │  - created_at, updated_at                             │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Request Flow Example (Create Task)

1. **Frontend**: User fills form, submits POST request
   ```javascript
   fetch('/api/v1/tasks', {
     method: 'POST',
     body: JSON.stringify({ title: "Buy groceries", description: "Milk, eggs" })
   })
   ```

2. **API Layer**: FastAPI receives request, applies CORS middleware
   - Validates CORS origin
   - Routes to `POST /api/v1/tasks` handler

3. **Validation**: Pydantic validates request against TaskCreate schema
   - Checks title is non-empty (min_length=1)
   - Checks title length (max_length=500)
   - Trims whitespace from title
   - Validates description length if provided (max_length=5000)
   - Returns 400 if validation fails

4. **Database**: SQLModel creates Task instance and persists to PostgreSQL
   - Auto-generates ID (SERIAL primary key)
   - Sets completed=false (default)
   - Sets created_at=NOW() (server default)
   - Sets updated_at=NOW() (server default)

5. **Response**: Convert Task model to TaskResponse schema
   - Serialize datetime fields to ISO 8601 format
   - Return 201 Created with task JSON

6. **Frontend**: Receives response, updates UI
   - Add new task to task list
   - Clear form inputs

---

## Implementation Phases

### Phase 0: Research & Technology Selection ✅ COMPLETE

**Output**: `research.md` with 16 technology decisions

**Key Decisions**:
1. Backend: Python 3.11+ + FastAPI 0.104+ + SQLModel 0.0.14+
2. Database: PostgreSQL 15+ (prod), SQLite (test)
3. Validation: Pydantic v2
4. Testing: pytest 8.0+ with pytest-asyncio
5. Migrations: Alembic 1.13+
6. Error Handling: Structured JSON responses
7. Logging: Python logging with JSON format
8. API Versioning: URL path `/api/v1/...`
9. CORS: FastAPI CORSMiddleware
10. Structure: Monorepo with backend/ and frontend/

**Status**: ✅ All technology choices resolved. No NEEDS CLARIFICATION markers remain.

---

### Phase 1: Design & Contracts ✅ COMPLETE

**Output**: `data-model.md`, `contracts/`, `quickstart.md`

#### Data Model (`data-model.md`)

**Entity**: Task
- **Fields**: id, title, description, completed, created_at, updated_at
- **Constraints**: Title NOT NULL, title length ≤ 500, description length ≤ 5000
- **Indexes**: Primary key (id), completed (filter), created_at (ordering)
- **Migrations**: Alembic migration script for tasks table creation

**Pydantic Schemas**:
- TaskCreate: For POST requests (title required, description optional)
- TaskUpdate: For PUT requests (all fields optional, partial updates)
- TaskResponse: For all read operations (complete task object)
- TaskListResponse: For list endpoint (tasks array + total count)

#### API Contracts (`contracts/`)

**OpenAPI 3.1.0 Specification**: `contracts/openapi.yaml`

**Endpoints**:
1. GET /api/v1/tasks - List all tasks (with optional ?completed= filter)
2. POST /api/v1/tasks - Create new task
3. GET /api/v1/tasks/{id} - Get single task
4. PUT /api/v1/tasks/{id} - Update task (partial updates supported)
5. DELETE /api/v1/tasks/{id} - Delete task
6. PATCH /api/v1/tasks/{id}/complete - Mark complete
7. PATCH /api/v1/tasks/{id}/incomplete - Mark incomplete

**Error Format** (consistent across all endpoints):
```json
{
  "error": {
    "code": "VALIDATION_ERROR" | "NOT_FOUND" | "SERVER_ERROR",
    "message": "Human-readable description",
    "details": {}
  }
}
```

#### Quickstart Guide (`quickstart.md`)

**Sections**:
1. Prerequisites (Python 3.11+, PostgreSQL 15+)
2. Virtual environment setup
3. Dependency installation
4. Environment configuration (.env file)
5. Database setup (local PostgreSQL or Docker)
6. Database migrations (Alembic)
7. Running the backend server (uvicorn)
8. Verification tests (cURL examples)
9. Running tests (pytest)
10. Development workflow (TDD cycle)
11. Troubleshooting common issues

**Status**: ✅ All Phase 1 artifacts complete and validated.

---

### Phase 2: Task Generation (NEXT STEP)

**Command**: `/sp.tasks`

**Output**: `tasks.md` with detailed task breakdown

**Expected Structure**:
- Setup phase (project initialization, dependencies)
- Foundational phase (database, configuration, error handling)
- User Story 1 (Create and View Tasks - P1)
- User Story 3 (Mark Complete/Incomplete - P1)
- User Story 2 (Update Task Details - P2)
- User Story 4 (Delete Tasks - P2)
- User Story 5 (Filter Tasks by Status - P3)
- Polish phase (documentation, cleanup)

**Task Characteristics**:
- Atomic tasks (can be completed independently)
- Testable tasks (clear acceptance criteria)
- TDD tasks (write test, implement, refactor)
- Organized by user story (supports incremental delivery)
- Parallel opportunities marked ([P] for parallelizable tasks)

---

## Testing Strategy

### Test Pyramid

```
         ▲
        / \
       /   \
      / E2E \          ← Phase 2: Out of scope (browser tests)
     /───────\
    /   API   \        ← Phase 2: Integration tests (primary focus)
   /───────────\
  / Unit Tests  \      ← Phase 2: Unit tests (business logic)
 /───────────────\
```

### Phase 2 Test Coverage

#### Integration Tests (Primary Focus)

**File**: `tests/integration/test_tasks.py`

**Test Categories**:
1. **Create Task Tests**:
   - test_create_task_with_description (201 Created)
   - test_create_task_without_description (201 Created)
   - test_create_task_empty_title (400 Bad Request)
   - test_create_task_title_too_long (400 Bad Request)
   - test_create_task_whitespace_title (400 Bad Request)

2. **List Tasks Tests**:
   - test_list_tasks_empty (200 OK, empty array)
   - test_list_tasks_multiple (200 OK, ordered by created_at DESC)
   - test_list_tasks_filter_incomplete (200 OK, only incomplete)
   - test_list_tasks_filter_complete (200 OK, only complete)

3. **Get Task Tests**:
   - test_get_task_success (200 OK)
   - test_get_task_not_found (404 Not Found)

4. **Update Task Tests**:
   - test_update_task_title (200 OK, updated_at changed)
   - test_update_task_description (200 OK)
   - test_update_task_partial (200 OK, only specified fields change)
   - test_update_task_not_found (404 Not Found)
   - test_update_task_empty_title (400 Bad Request)

5. **Delete Task Tests**:
   - test_delete_task_success (200 OK)
   - test_delete_task_not_found (404 Not Found)
   - test_delete_task_already_deleted (404 Not Found)

6. **Complete/Incomplete Tests**:
   - test_mark_task_complete (200 OK, completed=true)
   - test_mark_task_incomplete (200 OK, completed=false)
   - test_toggle_completion_not_found (404 Not Found)

#### Unit Tests (If Service Layer Added)

**File**: `tests/unit/test_task_service.py` (optional)

**Purpose**: Test business logic if extracted to service layer

**Note**: Phase 2 keeps logic simple (direct database operations in route handlers). Service layer is optional complexity and may be deferred.

#### Contract Tests (OpenAPI Validation)

**Tool**: schemathesis

**Purpose**: Validate backend responses match OpenAPI contract

**Example**:
```python
import schemathesis

schema = schemathesis.from_path("specs/001-phase2-web-app/contracts/openapi.yaml")

@schema.parametrize()
def test_api_contract(case):
    response = case.call()
    case.validate_response(response)
```

### Coverage Targets

- **Backend**: 80% minimum (constitutional requirement)
- **Frontend**: 70% minimum (constitutional requirement)
- **Critical Paths**: 100% (CRUD operations, validation, error handling)

### Test Database Strategy

- **Production**: PostgreSQL 15+ (persistent database)
- **Development**: PostgreSQL 15+ (local instance)
- **Testing**: SQLite in-memory (fast, isolated, no cleanup needed)

**Rationale**: SQLite in-memory provides:
- Fast test execution (no network latency)
- Automatic cleanup (database destroyed after test)
- No test pollution (each test gets fresh database)
- CI/CD friendly (no external dependencies)

---

## Deployment Strategy (Phase 2 Scope)

### Development Environment

**Backend**:
- Local Python virtual environment (venv)
- Local PostgreSQL instance or Docker container
- Uvicorn dev server with hot reload

**Frontend**:
- Node.js with npm
- Next.js dev server (npm run dev)

**Database**:
- PostgreSQL for backend development
- SQLite for testing

### Phase 2 Deployment Limitations

**NOT INCLUDED in Phase 2** (constitutional restrictions):
- Docker containerization (Phase 4)
- Kubernetes orchestration (Phase 4)
- Cloud deployment automation (Phase 4)
- Production-grade observability (Phase 4)
- CI/CD pipelines (Phase 4)

**Phase 2 Deployment**: Local development only. Production deployment is Phase 4 concern.

---

## Risk Analysis

### Technical Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Database connection failures | Medium | High | Implement connection pooling, retry logic, graceful error handling |
| Concurrent update conflicts | Low | Medium | Document "last write wins" strategy, defer optimistic locking to Phase 4 |
| Performance degradation with many tasks | Low | Medium | Add indexes on frequently queried columns, measure performance with 100+ tasks |
| Frontend/backend API contract mismatches | Medium | High | Use OpenAPI contract for validation, contract testing with schemathesis |
| Phase creep (adding Phase 3/4 features) | High | High | Strict constitution enforcement, code review for scope violations |

### Process Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Skipping TDD cycle | Medium | High | Code review enforces test-first, constitution requires 80% coverage |
| Manual coding by human | Low | Critical | Constitution prohibits manual coding, all code generated by AI agents |
| Violating phase boundaries | Medium | High | Constitution check in code review, explicit out-of-scope documentation |

---

## Success Criteria

### Planning Phase Success (Current Phase)

✅ **All Phase 0 artifacts complete**: research.md generated
✅ **All Phase 1 artifacts complete**: data-model.md, contracts/, quickstart.md generated
✅ **All constitution gates pass**: No violations detected
✅ **All technology decisions made**: No NEEDS CLARIFICATION markers
✅ **API contracts complete**: OpenAPI 3.1.0 specification generated

**Status**: ✅ **PLANNING PHASE COMPLETE**

### Implementation Phase Success (Future)

**Will be measured after `/sp.tasks` and `/sp.implement`:**
- [ ] All 5 user stories implemented and tested
- [ ] All 7 API endpoints functional
- [ ] All 15 functional requirements met
- [ ] All 10 success criteria achieved
- [ ] 80%+ backend test coverage
- [ ] All integration tests passing
- [ ] OpenAPI contract validation passing
- [ ] No Phase 3/4 features included (scope compliance)

---

## Next Steps

### Immediate Next Action

**Command**: `/sp.tasks`

**Purpose**: Generate detailed task breakdown for implementation

**Expected Output**: `specs/001-phase2-web-app/tasks.md` with:
- Setup tasks (project initialization)
- Foundational tasks (database, config, error handling)
- User story tasks (organized by priority)
- Test tasks (TDD cycle for each feature)
- Polish tasks (documentation, cleanup)

**Estimated Task Count**: 40-60 tasks organized by user story and priority

### Implementation Workflow

1. **Task Generation** (`/sp.tasks`):
   - Generate atomic, testable tasks
   - Organize by user story priority
   - Define parallel execution opportunities
   - Output: tasks.md

2. **Implementation** (`/sp.implement`):
   - Execute tasks in order (respect dependencies)
   - Follow TDD cycle (Red-Green-Refactor)
   - Run tests after each task
   - Commit after logical groups

3. **Verification**:
   - All tests passing (pytest)
   - Coverage meets threshold (80%+)
   - API contract validation passing
   - Acceptance criteria met for each user story

4. **Commit & PR** (`/sp.git.commit_pr`):
   - Create commit with conventional commit message
   - Push to feature branch
   - Create pull request with summary
   - Link to spec, plan, and tasks

---

## Appendix

### File Inventory

**Planning Artifacts** (Complete):
- ✅ `specs/001-phase2-web-app/spec.md` - Feature specification
- ✅ `specs/001-phase2-web-app/plan.md` - This file (implementation plan)
- ✅ `specs/001-phase2-web-app/research.md` - Technology research
- ✅ `specs/001-phase2-web-app/data-model.md` - Database schema
- ✅ `specs/001-phase2-web-app/contracts/openapi.yaml` - API specification
- ✅ `specs/001-phase2-web-app/contracts/README.md` - Contract documentation
- ✅ `specs/001-phase2-web-app/quickstart.md` - Developer onboarding
- ✅ `specs/001-phase2-web-app/checklists/requirements.md` - Quality checklist

**Implementation Artifacts** (Pending `/sp.tasks`):
- ⏳ `specs/001-phase2-web-app/tasks.md` - Task breakdown

### References

- **Constitution**: `.specify/memory/constitution.md` (Version 2.0.0)
- **Specification**: `specs/001-phase2-web-app/spec.md`
- **FastAPI Docs**: [fastapi.tiangolo.com](https://fastapi.tiangolo.com)
- **SQLModel Docs**: [sqlmodel.tiangolo.com](https://sqlmodel.tiangolo.com)
- **Pydantic Docs**: [docs.pydantic.dev](https://docs.pydantic.dev)
- **Alembic Docs**: [alembic.sqlalchemy.org](https://alembic.sqlalchemy.org)

---

**Planning Phase Complete** | **Ready for Task Generation** | **Next Command**: `/sp.tasks`
