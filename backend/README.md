# Todo API Backend

A RESTful API for managing todo tasks, built with FastAPI and SQLModel.

## Quickstart

### Prerequisites

- Python 3.11+
- PostgreSQL 15+ (or use Neon Serverless PostgreSQL)

### Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # on Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

4. Run migrations:
   ```bash
   alembic upgrade head
   ```

5. Start the server:
   ```bash
   uvicorn src.main:app --reload
   ```

## API Documentation

Once the server is running, access the automatic API documentation at:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

## API Endpoints

### Tasks API (`/api/v1/tasks`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/tasks` | Create a new task |
| GET | `/api/v1/tasks` | List all tasks (with optional `?completed=true/false` filter) |
| GET | `/api/v1/tasks/{id}` | Get a single task by ID |
| PUT | `/api/v1/tasks/{id}` | Update a task (partial updates supported) |
| DELETE | `/api/v1/tasks/{id}` | Delete a task |
| PATCH | `/api/v1/tasks/{id}/complete` | Mark task as complete |
| PATCH | `/api/v1/tasks/{id}/incomplete` | Mark task as incomplete |

### Request/Response Examples

#### Create Task

**Request:**
```bash
POST /api/v1/tasks
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-01-09T00:00:00Z",
  "updated_at": "2026-01-09T00:00:00Z"
}
```

#### List Tasks

**Request:**
```bash
GET /api/v1/tasks
```

**Response (200 OK):**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-01-09T00:00:00Z",
      "updated_at": "2026-01-09T00:00:00Z"
    }
  ],
  "total": 1
}
```

#### Filter by Status

```bash
GET /api/v1/tasks?completed=false  # Only incomplete tasks
GET /api/v1/tasks?completed=true   # Only complete tasks
```

### Error Responses

All errors follow a consistent format:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable description",
    "details": {}
  }
}
```

| Status Code | Error Code | Description |
|-------------|------------|-------------|
| 400 | VALIDATION_ERROR | Invalid input data |
| 404 | NOT_FOUND | Task not found |
| 500 | SERVER_ERROR | Internal server error |

### Validation Rules

- **Title**: Required, 1-500 characters, cannot be whitespace-only
- **Description**: Optional, maximum 5000 characters
- **Completed**: Boolean, defaults to false

## Testing

Run the test suite:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=src --cov-report=html
```

## Project Structure

```
backend/
├── src/
│   ├── main.py           # FastAPI application entry point
│   ├── config.py         # Environment configuration
│   ├── database.py       # SQLModel database connection
│   ├── models/
│   │   └── task.py       # Task SQLModel entity
│   ├── schemas/
│   │   └── task.py       # Pydantic request/response schemas
│   ├── api/
│   │   └── v1/
│   │       └── tasks.py  # Task API endpoints
│   └── utils/
│       ├── errors.py     # Error handling utilities
│       └── logging.py    # JSON logging setup
├── alembic/
│   ├── versions/         # Database migration scripts
│   ├── env.py            # Alembic environment configuration
│   └── script.py.mako    # Migration template
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── alembic.ini           # Alembic configuration
└── README.md            # This file
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | Required |
| DATABASE_URL_TEST | SQLite test database | `sqlite:///:memory:` |
| API_VERSION | API version prefix | `v1` |
| CORS_ORIGINS | Comma-separated CORS origins | `http://localhost:3000` |
| LOG_LEVEL | Logging level | `INFO` |
| APP_NAME | Application name | `Todo App` |
| APP_VERSION | Application version | `1.0.0` |

## License

MIT
