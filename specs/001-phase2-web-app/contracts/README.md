# API Contracts: Phase 2 - Todo Web Application

**Date**: 2026-01-06
**API Version**: v1
**Base URL**: `/api/v1`

---

## Overview

This directory contains the API contract specifications for the Phase 2 Todo Web Application. The contracts define the interface between backend and frontend, serving as the source of truth for API behavior.

**Contract Format**: OpenAPI 3.1.0 (openapi.yaml)

---

## Endpoints Summary

| Method | Endpoint | Purpose | User Story |
|--------|----------|---------|------------|
| GET | `/api/v1/tasks` | List all tasks (with optional filter) | US1, US5 |
| POST | `/api/v1/tasks` | Create a new task | US1 |
| GET | `/api/v1/tasks/{id}` | Get a single task by ID | US1 |
| PUT | `/api/v1/tasks/{id}` | Update a task | US2 |
| DELETE | `/api/v1/tasks/{id}` | Delete a task | US4 |
| PATCH | `/api/v1/tasks/{id}/complete` | Mark task as complete | US3 |
| PATCH | `/api/v1/tasks/{id}/incomplete` | Mark task as incomplete | US3 |

---

## Request/Response Format

### Success Responses

**Task Object**:
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-01-06T12:00:00Z",
  "updated_at": "2026-01-06T12:00:00Z"
}
```

**Task List**:
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-01-06T12:00:00Z",
      "updated_at": "2026-01-06T12:00:00Z"
    }
  ],
  "total": 1
}
```

### Error Responses

**Standard Error Format**:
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

---

## HTTP Status Codes

| Status Code | Meaning | When Used |
|-------------|---------|-----------|
| 200 OK | Success (read/update/delete) | GET, PUT, DELETE successful |
| 201 Created | Resource created | POST /tasks successful |
| 400 Bad Request | Validation error | Empty title, invalid input |
| 404 Not Found | Resource not found | Task ID doesn't exist |
| 500 Internal Server Error | Server error | Database failure, unexpected error |

---

## Validation Rules

### Title
- **Required**: Yes (for creation)
- **Optional**: Yes (for updates - partial update supported)
- **Min Length**: 1 character (non-empty, non-whitespace)
- **Max Length**: 500 characters
- **Trimming**: Leading/trailing whitespace removed

### Description
- **Required**: No
- **Min Length**: 0 characters
- **Max Length**: 5000 characters
- **Nullable**: Yes

### Completed
- **Required**: No (defaults to false)
- **Type**: Boolean (true/false)
- **Nullable**: No (must be boolean)

---

## Testing the API

### Interactive Documentation

Once the backend is running:
- **Swagger UI**: `http://localhost:8000/api/v1/docs`
- **ReDoc**: `http://localhost:8000/api/v1/redoc`
- **OpenAPI Spec**: `http://localhost:8000/api/v1/openapi.json`

### Example Requests (cURL)

**Create Task**:
```bash
curl -X POST "http://localhost:8000/api/v1/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

**List Tasks**:
```bash
curl "http://localhost:8000/api/v1/tasks"
```

**Filter Incomplete Tasks**:
```bash
curl "http://localhost:8000/api/v1/tasks?completed=false"
```

**Get Task by ID**:
```bash
curl "http://localhost:8000/api/v1/tasks/1"
```

**Update Task**:
```bash
curl -X PUT "http://localhost:8000/api/v1/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries (updated)"}'
```

**Mark Complete**:
```bash
curl -X PATCH "http://localhost:8000/api/v1/tasks/1/complete"
```

**Mark Incomplete**:
```bash
curl -X PATCH "http://localhost:8000/api/v1/tasks/1/incomplete"
```

**Delete Task**:
```bash
curl -X DELETE "http://localhost:8000/api/v1/tasks/1"
```

---

## Contract Testing

### Contract Test Strategy

**Purpose**: Validate that backend implementation matches API contract

**Tools**: pytest + schemathesis (OpenAPI-based contract testing)

**Test Coverage**:
1. All endpoints return correct status codes
2. Response schemas match OpenAPI definitions
3. Validation errors match expected format
4. Error responses match error schema

**Example Contract Test**:
```python
import schemathesis

schema = schemathesis.from_path("contracts/openapi.yaml")

@schema.parametrize()
def test_api_contract(case):
    """Test that API responses match OpenAPI contract"""
    response = case.call()
    case.validate_response(response)
```

---

## Contract Evolution

### Versioning Strategy

- **Current Version**: v1
- **Breaking Changes**: Require new version (v2, v3, etc.)
- **Non-Breaking Changes**: Can be added to v1
  - New optional fields in requests
  - New fields in responses (frontend must handle gracefully)
  - New endpoints under /api/v1/

### Phase 2 → Phase 3 Changes (Future)

When authentication is added in Phase 3:
- New endpoint: `POST /api/v1/auth/login`
- New endpoint: `POST /api/v1/auth/logout`
- All task endpoints require authentication header
- Tasks are isolated per user (user_id filter added)

**Version Strategy**: Likely requires v2 due to authentication being breaking change for existing clients.

---

## Files in This Directory

- **openapi.yaml**: Complete OpenAPI 3.1.0 specification
- **README.md**: This file (contract documentation and usage guide)

---

## Contract Compliance

### Specification Requirements Met

✅ **FR-001**: REST API endpoints for all CRUD operations
✅ **FR-008**: Structured JSON responses
✅ **FR-009**: Appropriate HTTP status codes (200/201/400/404/500)
✅ **FR-014**: Clear, user-friendly error messages
✅ **FR-015**: Filtering by completion status supported

### Constitutional Requirements Met

✅ **Section 7.II (API-First)**: API endpoints versioned (/api/v1/...)
✅ **Section 7.II (Documentation)**: OpenAPI/Swagger documentation included
✅ **Section 7.II (JSON Structure)**: Consistent error format {error: {code, message, details}}
✅ **Section 7.VII (Error Handling)**: HTTP error responses include error codes and messages

---

## Summary

API contracts are complete and ready for implementation. The OpenAPI specification serves as:
1. **Contract** between frontend and backend teams
2. **Documentation** for API consumers
3. **Test specification** for contract testing
4. **Code generation source** for client SDKs (if needed)

**Next Step**: Generate quickstart.md for developer onboarding
