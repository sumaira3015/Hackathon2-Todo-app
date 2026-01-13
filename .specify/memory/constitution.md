# Todo App Evolution Constitution

<!--
SYNC IMPACT REPORT:
- Version change: 1.0.0 → 2.0.0 (MAJOR: Significant constitutional restructuring to enforce Hackathon II phased evolution)
- Modified principles:
  - Added "Phased Evolution Mandate" as foundational principle (overrides all other principles)
  - Added "Spec-Driven Development Lifecycle" as hard constraint
  - Enhanced "Agent Responsibilities" with explicit AI coding agent constraints
  - Strengthened "No Manual Coding" as non-negotiable
  - Added "Phase Gate Requirements" for phase transitions
- Added sections:
  - "1. Purpose and Context" (Hackathon II context)
  - "2. Phased Evolution Mandate" (5-phase lifecycle)
  - "3. Non-Negotiable Rules (Hard Constraints)" (workflow enforcement)
  - "4. Required Workflow" (Specify → Plan → Tasks → Implement → Verify)
  - "5. Agent Responsibilities" (AI agent constraints)
  - "6. Phase-Specific Authority" (Phase 2 current scope)
  - Enhanced governance with phase transition requirements
- Removed sections: None (existing principles preserved and integrated)
- Templates requiring updates:
  ✅ .specify/templates/plan-template.md (already compatible)
  ✅ .specify/templates/spec-template.md (already compatible)
  ✅ .specify/templates/tasks-template.md (already compatible)
  ✅ .specify/templates/commands/sp.*.md (command files aligned)
- Follow-up TODOs: None
-->

## 1. Purpose and Context

**Project**: Todo App Evolution (Hackathon II: The Evolution of Todo)
**Organization**: Panaversity
**Framework**: Spec-Kit Plus (Spec-Driven Development)

The purpose of this project is to build a Todo application that evolves from:
- Phase 1: Console-based Python application
- Phase 2: Full-stack web application (Backend + Frontend)
- Phase 3: AI-powered application
- Phase 4: Cloud-native distributed system
- Phase 5: Production-ready system

**Primary Goal**: Master Spec-Driven Development (SDD) methodology, not manual coding.

**Current Phase**: Phase 2 (Web Application)

---

## 2. Phased Evolution Mandate

**FOUNDATIONAL PRINCIPLE**: This project MUST evolve through 5 mandatory phases. Each phase MUST be completed sequentially and independently.

### Phase Lifecycle Rules

1. **Sequential Execution**: Phases MUST NOT be skipped. Phase N+1 cannot begin until Phase N is complete.
2. **Phase Independence**: Each phase must be self-contained with clear entry/exit criteria.
3. **Backward Compatibility**: Later phases MUST NOT break functionality from earlier phases unless explicitly specified.
4. **Phase Gate Requirements**: Each phase requires:
   - Complete specification (spec.md)
   - Approved implementation plan (plan.md)
   - Testable task list (tasks.md)
   - All tasks completed and verified
   - Acceptance criteria met

### Phase Boundaries

**Phase 1 → Phase 2 Transition**:
- Phase 1 code serves as **architectural reference only**
- Phase 2 MUST NOT directly modify Phase 1 code
- Phase 2 implements web backend/frontend from specifications

**Phase 2 Scope (CURRENT)**:
- Backend API implementation (FastAPI)
- Frontend implementation (Next.js)
- Authentication (Better Auth)
- Database persistence (PostgreSQL/SQLite)
- API testing and validation

**Phase 2 EXCLUDES** (reserved for later phases):
- AI chatbot features (Phase 3)
- Kubernetes orchestration (Phase 4)
- Dapr integration (Phase 4)
- MCP tools (Phase 3)
- Advanced observability (Phase 4)

---

## 3. Non-Negotiable Rules (Hard Constraints)

These rules override ALL other considerations:

1. **NO Manual Coding**: Human developers MUST NOT write code manually. All code generation is performed by AI agents following specifications.
2. **NO Code Without Spec**: Code generation MUST NOT proceed without an approved specification.
3. **NO Phase Skipping**: Phases MUST be completed sequentially.
4. **NO Feature Creep**: Features beyond the current phase scope MUST be rejected.
5. **NO Unspecified Refactoring**: Code refactoring MUST NOT occur unless explicitly required by a specification update.
6. **NO Architectural Changes Without Specs**: Architectural decisions MUST be documented in specifications before implementation.

**Traceability Requirement**: Every line of code MUST map back to:
- A written specification (spec.md)
- An approved implementation plan (plan.md)
- An explicit task (tasks.md)

---

## 4. Required Workflow (MANDATORY)

All development MUST follow this lifecycle strictly:

```
Specify → Plan → Tasks → Implement → Verify
```

### Workflow Phases

1. **Specify** (`/sp.specify`): Create or update feature specification
   - User scenarios with priorities (P1, P2, P3)
   - Functional requirements
   - Success criteria
   - Output: `specs/<feature>/spec.md`

2. **Plan** (`/sp.plan`): Design implementation architecture
   - Technical research
   - Data model design
   - API contracts
   - Architecture decisions
   - Output: `specs/<feature>/plan.md`, `research.md`, `data-model.md`, `contracts/`

3. **Tasks** (`/sp.tasks`): Generate testable task list
   - Break plan into atomic tasks
   - Define dependencies
   - Organize by user story
   - Output: `specs/<feature>/tasks.md`

4. **Implement** (`/sp.implement`): Execute tasks
   - Follow TDD (Red-Green-Refactor)
   - Implement smallest viable change
   - Verify against acceptance criteria
   - Output: Source code + tests

5. **Verify**: Validation and acceptance
   - All tests pass
   - Coverage thresholds met
   - Acceptance criteria satisfied
   - Phase gate requirements met

**Violation Policy**: Deviating from this workflow invalidates the phase and requires restart from the violated step.

---

## 5. Agent Responsibilities

### AI Coding Agents (Gemini, Claude Code)

**MUST DO**:
- Read ALL relevant specifications before implementation
- Use Phase 1 code ONLY as architectural reference (read-only)
- Follow existing project structure and conventions
- Implement the smallest viable change
- Stop execution at phase boundaries
- Ask for clarification when specifications are ambiguous
- Create Prompt History Records (PHRs) for all interactions
- Suggest Architecture Decision Records (ADRs) for significant decisions

**MUST NOT DO**:
- Invent APIs, schemas, or features not in specifications
- Modify unrelated files
- Proceed without confirmation at checkpoints
- Skip phases or phase gates
- Add features beyond current phase scope
- Refactor code without specification approval
- Make architectural changes without ADR

**Verification Points** (Agents MUST stop and confirm):
- After reading specifications (confirm understanding)
- Before implementing each user story (confirm approach)
- After completing tasks for a user story (confirm acceptance)
- At phase boundaries (confirm phase completion)

---

## 6. Phase-Specific Authority

### Phase 2: Web Application (CURRENT PHASE)

**Phase 2 Authority (ALLOWED)**:
- Backend API implementation (FastAPI)
- Frontend implementation (Next.js + React)
- Authentication/authorization (Better Auth + JWT)
- Database operations (SQLModel + PostgreSQL)
- Input validation (Pydantic)
- API testing (pytest, integration tests)
- Component testing (Vitest, React Testing Library)
- Error handling and logging
- CORS configuration
- API versioning

**Phase 2 Restrictions (NOT ALLOWED)**:
- AI chatbot features
- LLM integrations
- Kubernetes manifests
- Docker Compose for production
- Dapr components
- MCP server tools
- Advanced distributed tracing
- Service mesh configuration
- Cloud deployment automation

**Disambiguation**: If a feature request is ambiguous about phase scope, agents MUST ask for clarification and confirm it belongs to Phase 2 before proceeding.

---

## 7. Core Technical Principles

### I. Monorepo Structure

The project MUST maintain a clear monorepo structure with separate `backend/` and `frontend/` directories. Each directory is self-contained with its own dependencies, configuration, and testing infrastructure.

**Rationale**: Separation of concerns while maintaining single-repository benefits (atomic commits, shared tooling, coordinated releases).

**Non-negotiable rules**:
- No cross-directory imports (backend code MUST NOT import from frontend and vice versa)
- Each directory MUST have its own package.json/requirements.txt and dependency management
- Shared types/contracts MUST be defined in backend and consumed by frontend via API
- Environment variables MUST be managed separately per directory

### II. API-First Development

All features MUST be implemented as API endpoints first, before frontend implementation. API contracts are the source of truth for system behavior.

**Rationale**: Enables parallel frontend/backend development, facilitates testing, supports future mobile/alternative clients.

**Non-negotiable rules**:
- API endpoints MUST be versioned (e.g., `/api/v1/...`)
- All endpoints MUST include OpenAPI/Swagger documentation
- API responses MUST follow consistent JSON structure: `{ data, error, metadata }`
- Authentication MUST be enforced at API layer, not frontend

### III. Test-First Development (TDD)

Tests MUST be written and approved before implementation. Follow strict Red-Green-Refactor cycle.

**Rationale**: Ensures code quality, prevents regression, enforces clear requirements understanding.

**Non-negotiable rules**:
- Backend: Unit tests for business logic, integration tests for API endpoints
- Frontend: Component tests for UI, integration tests for user flows
- Tests MUST fail first (Red), then implementation makes them pass (Green), then refactor
- Minimum 80% code coverage for backend, 70% for frontend
- All API endpoints MUST have integration tests with actual database

### IV. Type Safety & Data Validation

Strong typing MUST be enforced across the entire stack. Data validation MUST occur at system boundaries.

**Rationale**: Catch errors at compile time, improve IDE support, prevent runtime type errors, ensure data integrity.

**Non-negotiable rules**:
- Backend: SQLModel for database models with full type annotations
- Backend: Pydantic for request/response validation
- Frontend: TypeScript strict mode enabled
- Frontend: Zod or similar for runtime validation of API responses
- No `any` types except when interfacing with untyped third-party libraries (must be documented)

### V. Authentication & Authorization

Authentication MUST be handled by Better Auth on frontend, with JWT verification on backend. User isolation MUST be enforced at database query level.

**Rationale**: Secure by default, prevent unauthorized data access, enable multi-tenant architecture.

**Non-negotiable rules**:
- All protected API endpoints MUST verify JWT token
- Database queries MUST filter by authenticated user_id
- Passwords MUST never be stored in plain text
- Session tokens MUST have expiration
- CORS MUST be configured to allow only frontend origin

### VI. Database Integrity

SQLModel MUST be used for all database operations. Database schema MUST enforce referential integrity.

**Rationale**: Type-safe database operations, prevent orphaned records, ensure data consistency.

**Non-negotiable rules**:
- All tables MUST have primary keys
- Foreign keys MUST have ON DELETE CASCADE or ON DELETE SET NULL explicitly defined
- Database migrations MUST be versioned and reversible
- No raw SQL queries except for complex operations (must be documented and reviewed)
- Database queries in tests MUST use transactions that rollback

### VII. Error Handling & Observability

All errors MUST be handled explicitly. System MUST provide comprehensive logging and error tracking.

**Rationale**: Debuggability, operational visibility, user experience.

**Non-negotiable rules**:
- Backend: Structured logging with log levels (DEBUG, INFO, WARNING, ERROR)
- Backend: All exceptions MUST be caught and logged with context
- Backend: HTTP error responses MUST include error codes and user-friendly messages
- Frontend: Global error boundary for React components
- Frontend: User-visible errors MUST be actionable (e.g., "Email already exists" not "500 Server Error")
- No console.log in production code (use proper logging framework)

---

## 8. Technology Stack Requirements

### Backend Stack
- **Language**: Python 3.11+
- **Framework**: FastAPI 0.104+
- **ORM**: SQLModel 0.0.14+
- **Database**: PostgreSQL 15+ (development), SQLite (testing)
- **Testing**: pytest, pytest-asyncio
- **Validation**: Pydantic v2

### Frontend Stack
- **Language**: TypeScript 5.0+
- **Framework**: Next.js 14+ (App Router)
- **Authentication**: Better Auth
- **UI Library**: React 18+
- **Styling**: TailwindCSS (or CSS Modules)
- **Testing**: Vitest, React Testing Library
- **State Management**: React Context API (no Redux unless justified)

### Development Tools
- **Package Manager**: npm (frontend), pip + venv (backend)
- **Linting**: ESLint (frontend), Ruff (backend)
- **Formatting**: Prettier (frontend), Black (backend)
- **Version Control**: Git with conventional commits

---

## 9. Development Workflow

### Pre-commit Requirements
All commits MUST pass:
1. Linting (no warnings or errors)
2. Type checking (TypeScript strict mode, mypy)
3. Unit tests (minimum coverage threshold)
4. Formatting checks

### Code Review Requirements
All PRs MUST:
- Include tests for new functionality
- Update API documentation if endpoints changed
- Include migration scripts if database schema changed
- Pass CI/CD pipeline
- Have at least one approval
- Reference issue/ticket number

### Branching Strategy
- `main`: Production-ready code
- `develop`: Integration branch
- `feature/*`: Feature branches
- `fix/*`: Bug fix branches

### Release Process
1. All tests pass on `develop`
2. Version bump following semantic versioning
3. Generate changelog
4. Merge to `main`
5. Tag release
6. Deploy backend first, then frontend

---

## 10. Security Requirements

### Authentication Security
- JWT tokens MUST use strong secret keys (minimum 256 bits)
- Refresh tokens MUST be rotated
- Failed login attempts MUST be rate-limited
- Passwords MUST meet complexity requirements (enforced by Better Auth)

### API Security
- All endpoints MUST use HTTPS in production
- CORS MUST be restrictive (no wildcard origins)
- Rate limiting MUST be implemented on public endpoints
- Input validation MUST prevent SQL injection, XSS
- Sensitive data MUST NOT be logged

### Data Privacy
- User emails MUST be stored in lowercase normalized form
- Soft delete MUST be preferred over hard delete for audit trail
- User data export MUST be available (GDPR compliance)
- Database backups MUST be encrypted

---

## 11. Performance Standards

### Backend Performance
- API response time MUST be < 200ms for 95th percentile
- Database queries MUST use indexes for foreign keys
- N+1 queries MUST be avoided (use eager loading)
- API MUST support pagination for list endpoints

### Frontend Performance
- Initial page load MUST be < 3 seconds
- Time to Interactive (TTI) MUST be < 5 seconds
- Images MUST be optimized and lazy-loaded
- Bundle size MUST be monitored and kept minimal

---

## 12. Governance

### Constitution Authority
This constitution supersedes all other development practices. When conflicts arise, constitution principles take precedence.

### Amendment Process
Constitutional amendments MUST:
1. Be documented in an ADR (Architecture Decision Record)
2. Include rationale and impact analysis
3. Be reviewed by project lead
4. Update version number following semantic versioning
5. Trigger review of dependent templates (plan, spec, tasks)
6. Include Sync Impact Report at top of constitution file

### Version Semantics
- **MAJOR**: Backward-incompatible principle changes (e.g., removing TDD requirement, changing phase structure)
- **MINOR**: New principles added or material expansions
- **PATCH**: Clarifications, typo fixes, wording improvements

### Compliance Verification
- All PRs MUST verify compliance with relevant principles
- Complexity MUST be justified (link to ADR)
- Template changes MUST maintain consistency with constitution
- Phase transitions MUST verify all phase gate requirements
- Agents MUST create PHR (Prompt History Record) for all interactions

### Enforcement
Non-compliance with MUST requirements is blocking. PR approvers and AI agents are responsible for constitution enforcement.

### Phase Transition Requirements
Before transitioning to Phase N+1:
1. All Phase N tasks MUST be completed
2. All Phase N acceptance criteria MUST be met
3. All Phase N tests MUST pass
4. Phase N documentation MUST be complete
5. Phase transition ADR MUST be created
6. Constitution MUST be reviewed for Phase N+1 scope

---

**Version**: 2.0.0
**Ratified**: 2026-01-06
**Last Amended**: 2026-01-06
**Current Phase**: Phase 2 (Web Application)
