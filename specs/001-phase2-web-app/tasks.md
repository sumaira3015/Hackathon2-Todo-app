---
description: "Task breakdown for Phase 2 Todo Web Application implementation"
---

# Tasks: Phase 2 - Todo Web Application

**Input**: Design documents from `/specs/001-phase2-web-app/`
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/ ✅

**Tests**: Tests are NOT explicitly requested in the spec, so test tasks are excluded per template guidance.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story per priority (P1 → P2 → P3).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

This is a web application following monorepo structure:
- **Backend**: `backend/src/`, `backend/tests/`
- **Frontend**: `frontend/src/` (Phase 2 frontend implementation deferred to later iteration)
- **Database**: PostgreSQL 15+ (production), SQLite (testing)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure
**Duration Estimate**: Initial setup for backend development environment

- [ ] T001 Create monorepo directory structure: `backend/`, `frontend/`, `specs/`, with `.gitignore` for Python virtual environments
- [ ] T002 Initialize Python project in `backend/` with `requirements.txt` (FastAPI 0.104.1, uvicorn[standard] 0.24.0, sqlmodel 0.0.14, pydantic 2.5.0, alembic 1.13.0, psycopg2-binary 2.9.9, python-decouple 3.8, pytest 8.0.0, pytest-asyncio 0.23.0, httpx 0.25.2)
- [ ] T003 [P] Create Python virtual environment in `backend/venv/` and install dependencies
- [ ] T004 [P] Configure `.env.example` in `backend/` with DATABASE_URL, DATABASE_URL_TEST, API_VERSION, CORS_ORIGINS, LOG_LEVEL, APP_NAME, APP_VERSION
- [ ] T005 Create `backend/README.md` with quickstart instructions (copy from `specs/001-phase2-web-app/quickstart.md`)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Setup database configuration in `backend/src/database.py` with SQLModel engine, session factory, and async session support
- [ ] T007 Create base FastAPI app in `backend/src/main.py` with CORS middleware, API versioning (/api/v1), and error handlers
- [ ] T008 Configure Alembic migrations in `backend/alembic/` with `alembic.ini` and `env.py` pointing to SQLModel metadata
- [ ] T009 Create Task SQLModel entity in `backend/src/models/task.py` with fields: id (int, PK), title (str, max 500), description (str, max 5000, nullable), completed (bool, default false), created_at (datetime, auto), updated_at (datetime, auto)
- [ ] T010 Generate initial Alembic migration "Create tasks table" and apply with `alembic upgrade head`
- [ ] T011 Create Pydantic schemas in `backend/src/schemas/task.py`: TaskCreate (title required, description optional), TaskUpdate (all optional), TaskResponse (all fields), TaskListResponse (tasks array + total)
- [ ] T012 [P] Create configuration management in `backend/src/config.py` using python-decouple for environment variables
- [ ] T013 [P] Setup error handling utilities in `backend/src/utils/errors.py` with ErrorResponse model and exception handlers for validation errors, not found, and server errors
- [ ] T014 [P] Setup logging configuration in `backend/src/utils/logging.py` with JSON format and INFO level default

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks with title/description and view their complete task list

**Independent Test**: Create a new task via POST /api/v1/tasks, then retrieve task list via GET /api/v1/tasks and verify the task appears with correct title, description, completed=false, and timestamps

### Implementation for User Story 1

- [ ] T015 [P] [US1] Create POST /api/v1/tasks endpoint in `backend/src/api/v1/tasks.py` - accept TaskCreate schema, validate title non-empty after trim, create Task entity, return 201 with TaskResponse
- [ ] T016 [P] [US1] Create GET /api/v1/tasks endpoint in `backend/src/api/v1/tasks.py` - retrieve all tasks ordered by created_at DESC, return 200 with TaskListResponse
- [ ] T017 [P] [US1] Create GET /api/v1/tasks/{id} endpoint in `backend/src/api/v1/tasks.py` - retrieve single task by ID, return 200 with TaskResponse or 404 if not found
- [ ] T018 [US1] Add title validation to TaskCreate schema in `backend/src/schemas/task.py` - reject empty/whitespace-only titles with validation error
- [ ] T019 [US1] Add title length validation to TaskCreate schema - enforce 500 character maximum with user-friendly error message
- [ ] T020 [US1] Add description length validation to TaskCreate/TaskUpdate schemas - enforce 5000 character maximum with user-friendly error message
- [ ] T021 [US1] Register tasks router in `backend/src/main.py` under /api/v1 prefix
- [ ] T022 [US1] Add error handling for database connection failures in tasks endpoints - return 500 with generic message and log detailed error

**Checkpoint**: At this point, User Story 1 should be fully functional - users can create tasks and view their task list

---

## Phase 4: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P1) 🎯 MVP

**Goal**: Users can toggle task completion status to track which tasks are done vs pending

**Independent Test**: Create a task (default completed=false), mark it complete via PATCH /api/v1/tasks/{id}/complete (verify completed=true), then mark incomplete via PATCH /api/v1/tasks/{id}/incomplete (verify completed=false)

### Implementation for User Story 3

- [ ] T023 [P] [US3] Create PATCH /api/v1/tasks/{id}/complete endpoint in `backend/src/api/v1/tasks.py` - set completed=true, update updated_at, return 200 with TaskResponse or 404 if not found
- [ ] T024 [P] [US3] Create PATCH /api/v1/tasks/{id}/incomplete endpoint in `backend/src/api/v1/tasks.py` - set completed=false, update updated_at, return 200 with TaskResponse or 404 if not found
- [ ] T025 [US3] Verify updated_at timestamp auto-updates on completion status changes in `backend/src/models/task.py` (should be handled by SQLModel onupdate)

**Checkpoint**: At this point, User Stories 1 AND 3 should both work independently - users can create, view, and toggle task completion (core MVP complete)

---

## Phase 5: User Story 2 - Update Task Details (Priority: P2)

**Goal**: Users can modify task title and description after creation to fix typos or add details

**Independent Test**: Create a task with title "Buy grocies", update title to "Buy groceries" via PUT /api/v1/tasks/{id}, verify title changed and updated_at timestamp reflects change time

### Implementation for User Story 2

- [ ] T026 [US2] Create PUT /api/v1/tasks/{id} endpoint in `backend/src/api/v1/tasks.py` - accept TaskUpdate schema (partial updates supported), validate if title provided it's non-empty, update only provided fields, return 200 with TaskResponse or 404 if not found
- [ ] T027 [US2] Add partial update logic to PUT endpoint - only modify fields present in request body (title, description, completed), preserve other fields
- [ ] T028 [US2] Add validation to prevent updating title to empty/whitespace-only string - return 400 validation error if attempted
- [ ] T029 [US2] Verify updated_at timestamp auto-updates on field changes in Task model

**Checkpoint**: At this point, User Stories 1, 3, AND 2 should all work independently - users can create, view, toggle completion, and edit task details

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Users can permanently remove tasks that are no longer relevant (duplicates, canceled tasks)

**Independent Test**: Create a task, delete it via DELETE /api/v1/tasks/{id}, verify task no longer appears in task list and GET /api/v1/tasks/{id} returns 404

### Implementation for User Story 4

- [ ] T030 [US4] Create DELETE /api/v1/tasks/{id} endpoint in `backend/src/api/v1/tasks.py` - hard delete task from database, return 200 with success message {"message": "Task deleted successfully", "task_id": id} or 404 if not found
- [ ] T031 [US4] Add database cascade handling (if needed) for task deletion - ensure clean removal with no orphaned records
- [ ] T032 [US4] Verify attempting to delete non-existent task returns 404 with appropriate error message

**Checkpoint**: At this point, all P1 and P2 user stories are complete - full CRUD operations available (US1, US2, US3, US4)

---

## Phase 7: User Story 5 - Filter Tasks by Status (Priority: P3)

**Goal**: Users can filter task list to show only incomplete tasks (pending work) or only complete tasks (finished work)

**Independent Test**: Create 5 tasks (3 incomplete, 2 complete), filter by completed=false and verify only 3 incomplete tasks return, then filter by completed=true and verify only 2 complete tasks return

### Implementation for User Story 5

- [ ] T033 [US5] Add query parameter `completed: Optional[bool]` to GET /api/v1/tasks endpoint in `backend/src/api/v1/tasks.py`
- [ ] T034 [US5] Implement filtering logic in GET /api/v1/tasks - if completed parameter provided, filter results by completion status (true/false), if not provided return all tasks
- [ ] T035 [US5] Verify filtering returns correct task count in TaskListResponse.total field (count of filtered results, not all tasks)

**Checkpoint**: All user stories (US1-US5) should now be independently functional - complete Phase 2 feature set delivered

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [ ] T036 [P] Add API documentation examples in Swagger UI - ensure all endpoints have request/response examples matching `specs/001-phase2-web-app/contracts/openapi.yaml`
- [ ] T037 [P] Add comprehensive logging for all CRUD operations - log task creation, updates, deletions, and errors with sufficient context (task_id, operation type, error details)
- [ ] T038 [P] Verify all HTTP status codes match spec - 201 for POST, 200 for GET/PUT/PATCH/DELETE, 400 for validation errors, 404 for not found, 500 for server errors
- [ ] T039 [P] Verify all error responses follow standard format: `{"error": {"code": "...", "message": "...", "details": {...}}}`
- [ ] T040 [P] Add request/response validation middleware - ensure all responses match Pydantic schemas
- [ ] T041 Verify UTF-8 encoding support - test creating tasks with emojis, Arabic, Chinese characters in title/description
- [ ] T042 Test edge case: whitespace-only title rejected with validation error
- [ ] T043 Test edge case: title exceeding 500 characters rejected with validation error
- [ ] T044 Test edge case: description exceeding 5000 characters rejected with validation error
- [ ] T045 Test edge case: empty task list returns `{"tasks": [], "total": 0}` not error
- [ ] T046 Test edge case: database connection failure returns 500 error with generic message (detailed error in logs only)
- [ ] T047 Test edge case: concurrent updates to same task - last write wins, updated_at reflects final change
- [ ] T048 Run quickstart.md validation - follow all 11 steps and verify backend starts successfully, all endpoints accessible, can create/list/update/delete tasks
- [ ] T049 [P] Update `backend/README.md` with API endpoint documentation and OpenAPI spec location
- [ ] T050 [P] Verify all constitutional requirements met - check against `.specify/memory/constitution.md` Phase 2 authority (monorepo structure ✅, API-first ✅, no Phase 3/4 features ✅)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion (T001-T005) - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion (T006-T014)
  - User Story 1 (Phase 3): Can start after Foundational - No dependencies on other stories
  - User Story 3 (Phase 4): Can start after Foundational - No dependencies on other stories (works independently)
  - User Story 2 (Phase 5): Can start after Foundational - No dependencies on other stories (works independently)
  - User Story 4 (Phase 6): Can start after Foundational - No dependencies on other stories (works independently)
  - User Story 5 (Phase 7): Can start after Foundational - Extends User Story 1 GET /api/v1/tasks endpoint but independently testable
- **Polish (Phase 8)**: Depends on all user stories being complete (T015-T035)

### Within Each User Story

- Tasks within a story can generally run in parallel if marked [P] (different files/endpoints)
- Validation tasks (T018-T020) depend on schema creation (T011 from Foundational)
- Router registration (T021) depends on endpoint creation (T015-T017)
- Edge case testing (T041-T047) depends on implementation being complete

### Parallel Opportunities

- **Setup Phase**: T003, T004, T005 can run in parallel (different files)
- **Foundational Phase**: T012 (config), T013 (errors), T014 (logging) can run in parallel - all independent utilities
- **User Story 1**: T015, T016, T017 can run in parallel (different endpoint functions in same file - careful merge needed)
- **User Story 3**: T023, T024 can run in parallel (different endpoint functions)
- **Once Foundational complete**: User Stories 1, 2, 3, 4, 5 can ALL start in parallel if team has capacity (different endpoints, independently testable)
- **Polish Phase**: T036, T037, T038, T039, T040, T049, T050 can run in parallel (different concerns)

---

## Parallel Example: After Foundational Phase Complete

```bash
# With multiple developers, launch all user stories in parallel:
Developer A: Phase 3 (User Story 1 - Create and View Tasks) - T015-T022
Developer B: Phase 4 (User Story 3 - Mark Complete/Incomplete) - T023-T025
Developer C: Phase 5 (User Story 2 - Update Task Details) - T026-T029
Developer D: Phase 6 (User Story 4 - Delete Tasks) - T030-T032
Developer E: Phase 7 (User Story 5 - Filter by Status) - T033-T035

# Each story is independently testable and deliverable
```

---

## Implementation Strategy

### MVP First (Minimum Viable Product - P1 Stories Only)

**Goal**: Deliver core value as fast as possible

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 2: Foundational (T006-T014) - CRITICAL BLOCKER
3. Complete Phase 3: User Story 1 (T015-T022) - Create and View Tasks
4. Complete Phase 4: User Story 3 (T023-T025) - Mark Complete/Incomplete
5. **STOP and VALIDATE**: Test US1 and US3 independently - can users create, view, and complete tasks?
6. Run quickstart validation (T048) for MVP
7. Deploy/demo MVP if ready

**MVP Delivered**: Users can create tasks, view their task list, and mark tasks complete/incomplete

### Incremental Delivery (Add P2 Stories)

**Goal**: Add valuable features incrementally without breaking MVP

1. Complete MVP (Phases 1-4)
2. Add Phase 5: User Story 2 (T026-T029) - Update Task Details
3. **VALIDATE**: Test US2 independently - can users edit task titles/descriptions?
4. Add Phase 6: User Story 4 (T030-T032) - Delete Tasks
5. **VALIDATE**: Test US4 independently - can users delete tasks?
6. Deploy/demo with full CRUD operations

**Incremental Delivered**: Full CRUD operations (Create, Read, Update, Delete)

### Full Feature Set (Add P3 Stories)

**Goal**: Complete all Phase 2 requirements

1. Complete MVP + P2 stories (Phases 1-6)
2. Add Phase 7: User Story 5 (T033-T035) - Filter Tasks by Status
3. **VALIDATE**: Test US5 independently - can users filter by completed status?
4. Complete Phase 8: Polish (T036-T050) - Cross-cutting concerns and edge cases
5. Final validation with quickstart guide
6. Deploy/demo complete Phase 2 system

**Full Delivered**: All 5 user stories + polished error handling, logging, validation

### Parallel Team Strategy

**Goal**: Maximize throughput with multiple developers

1. **Team together**: Complete Setup (Phase 1) + Foundational (Phase 2) - T001-T014
2. **Once Foundational done**, split team:
   - Developer A: User Story 1 (Phase 3) - T015-T022
   - Developer B: User Story 3 (Phase 4) - T023-T025
   - Developer C: User Story 2 (Phase 5) - T026-T029
   - Developer D: User Story 4 (Phase 6) - T030-T032
   - Developer E: User Story 5 (Phase 7) - T033-T035
3. Stories complete and integrate independently
4. **Team together**: Complete Polish (Phase 8) - T036-T050

**Parallel Delivered**: All user stories completed faster with independent integration

---

## Technical Notes

### File Structure

Based on `plan.md` and `research.md`, expected backend structure:

```
backend/
├── src/
│   ├── main.py              # FastAPI app entry point (T007, T021)
│   ├── config.py            # Environment config (T012)
│   ├── database.py          # SQLModel session management (T006)
│   ├── models/
│   │   └── task.py          # Task SQLModel entity (T009)
│   ├── schemas/
│   │   └── task.py          # Pydantic request/response schemas (T011)
│   ├── api/
│   │   └── v1/
│   │       └── tasks.py     # Task endpoints (T015-T017, T023-T024, T026, T030, T033-T034)
│   └── utils/
│       ├── errors.py        # Error handling (T013)
│       └── logging.py       # Logging setup (T014)
├── tests/
│   ├── integration/         # (Tests not requested in spec)
│   └── unit/                # (Tests not requested in spec)
├── alembic/                 # Database migrations (T008, T010)
├── requirements.txt         # Python dependencies (T002)
├── .env.example             # Environment template (T004)
└── README.md                # Quickstart guide (T005)
```

### Technology Stack (from research.md)

- **Backend**: Python 3.11+, FastAPI 0.104+, uvicorn 0.24+
- **ORM**: SQLModel 0.0.14+
- **Validation**: Pydantic v2
- **Database**: PostgreSQL 15+ (production), SQLite (testing - in-memory)
- **Migrations**: Alembic 1.13+
- **Testing**: pytest 8.0+ (tests not requested in spec, but framework available)

### Validation Rules (from spec.md)

- **Title**: Required, non-empty after trim, max 500 characters
- **Description**: Optional, max 5000 characters if provided
- **Completed**: Boolean, defaults to false
- **ID**: Auto-generated sequential integer
- **Timestamps**: Auto-managed (created_at immutable, updated_at auto-updates)

### API Endpoints (from contracts/)

| Method | Endpoint | Task IDs | User Story |
|--------|----------|----------|------------|
| POST | /api/v1/tasks | T015 | US1 |
| GET | /api/v1/tasks | T016, T033-T034 | US1, US5 |
| GET | /api/v1/tasks/{id} | T017 | US1 |
| PUT | /api/v1/tasks/{id} | T026-T028 | US2 |
| DELETE | /api/v1/tasks/{id} | T030 | US4 |
| PATCH | /api/v1/tasks/{id}/complete | T023 | US3 |
| PATCH | /api/v1/tasks/{id}/incomplete | T024 | US3 |

### Constitutional Compliance (from constitution.md v2.0.0)

- ✅ **Monorepo Structure**: backend/ + frontend/ separation (T001)
- ✅ **API-First Development**: Backend API designed before frontend (all tasks backend-focused)
- ✅ **Phase 2 Scope Compliance**: No authentication (single-user), no Docker, no AI features, no Phase 3/4 features
- ✅ **Type Safety**: SQLModel + Pydantic end-to-end type safety (T009, T011)
- ✅ **Database Integrity**: PostgreSQL with migrations (T006, T008, T010)
- ✅ **Error Handling**: Structured error responses (T013, T039)
- ✅ **Validation**: Input validation at API layer (T018-T020, T028)

---

## Task Breakdown Summary

- **Total Tasks**: 50 tasks (T001-T050)
- **Setup Phase**: 5 tasks (T001-T005)
- **Foundational Phase**: 9 tasks (T006-T014) - BLOCKS all user stories
- **User Story 1 (P1)**: 8 tasks (T015-T022) - Create and View Tasks
- **User Story 3 (P1)**: 3 tasks (T023-T025) - Mark Complete/Incomplete
- **User Story 2 (P2)**: 4 tasks (T026-T029) - Update Task Details
- **User Story 4 (P2)**: 3 tasks (T030-T032) - Delete Tasks
- **User Story 5 (P3)**: 3 tasks (T033-T035) - Filter by Status
- **Polish Phase**: 15 tasks (T036-T050) - Cross-cutting concerns

**MVP Tasks (P1)**: T001-T025 (25 tasks) - Delivers core create, view, complete functionality

**Full CRUD (P1+P2)**: T001-T032 (32 tasks) - Delivers all CRUD operations

**Complete Phase 2 (P1+P2+P3)**: T001-T050 (50 tasks) - Delivers all spec requirements

---

## Notes

- **[P] tasks**: Different files or independent concerns, can run in parallel
- **[Story] label**: Maps task to specific user story for traceability (US1, US2, US3, US4, US5)
- **Each user story independently completable**: Can test US1 without US2, US3 without US4, etc.
- **Tests NOT included**: Spec does not explicitly request test tasks, so per template guidance, test tasks are excluded
- **Commit strategy**: Commit after each task or logical group (e.g., commit after T015-T017 for US1 endpoints)
- **Stop at checkpoints**: Validate each user story independently before proceeding to next
- **Avoid**: Vague tasks, same-file conflicts (coordinate T015-T017 merge in `tasks.py`), cross-story dependencies that break independence

---

**Phase 2 Task Generation Complete** | **Ready for Implementation**
