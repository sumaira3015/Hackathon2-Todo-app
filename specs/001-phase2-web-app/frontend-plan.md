# Frontend Implementation Plan: Phase 2 Todo Web Application

**Feature Branch**: `001-phase2-web-app`
**Date**: 2026-01-09
**Input**: `frontend-spec.md`, `contracts/openapi.yaml`

---

## Summary

This plan defines the frontend implementation for the Phase 2 Todo Web Application. The frontend will be a Next.js 14+ application that consumes the REST API implemented in the backend.

---

## Technical Context

**Language/Version**: TypeScript 5.0+
**Primary Framework**: Next.js 14+ (App Router)
**Styling**: CSS Modules (simple, no additional dependencies)
**State Management**: React Context API + useState/useReducer
**API Client**: Fetch API with custom hooks
**Testing**: Vitest + React Testing Library
**Target Platform**: Web browser (responsive)

---

## Project Structure

```
frontend/
├── public/
│   └── favicon.ico
├── src/
│   ├── app/
│   │   ├── globals.css          # Global styles
│   │   ├── layout.tsx           # Root layout
│   │   ├── page.tsx             # Home page (task list)
│   │   └── api/                 # API route handlers (optional)
│   ├── components/
│   │   ├── TaskList/
│   │   │   ├── TaskList.tsx     # Main task list container
│   │   │   ├── TaskItem.tsx     # Individual task display
│   │   │   └── TaskList.module.css
│   │   ├── TaskForm/
│   │   │   ├── TaskForm.tsx     # Create/edit task form
│   │   │   └── TaskForm.module.css
│   │   ├── Filters/
│   │   │   ├── FilterTabs.tsx   # All/Active/Completed tabs
│   │   │   └── FilterTabs.module.css
│   │   └── ui/
│   │       ├── Button.tsx       # Reusable button
│   │       ├── Input.tsx        # Reusable input
│   │       ├── Modal.tsx        # Confirmation modal
│   │       └── ui.module.css
│   ├── lib/
│   │   ├── api.ts               # API client functions
│   │   ├── types.ts             # TypeScript type definitions
│   │   └── utils.ts             # Utility functions
│   ├── hooks/
│   │   ├── useTasks.ts          # Task CRUD operations hook
│   │   ├── useTaskForm.ts       # Form validation hook
│   │   └── useFilter.ts         # Filter state hook
│   └── context/
│       └── TaskContext.tsx      # Global task state (optional)
├── package.json
├── tsconfig.json
├── next.config.js
├── .env.example
├── .eslintrc.json
├── vitest.config.ts
└── README.md
```

---

## API Integration

### Base Configuration

```typescript
// src/lib/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

interface Task {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

interface TaskCreate {
  title: string;
  description?: string;
}

interface TaskUpdate {
  title?: string;
  description?: string;
  completed?: boolean;
}

interface TaskListResponse {
  tasks: Task[];
  total: number;
}

interface ErrorResponse {
  error: {
    code: string;
    message: string;
    details: Record<string, unknown>;
  };
}
```

### API Functions

```typescript
// src/lib/api.ts
async function fetchAPI<T>(endpoint: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
  });

  if (!response.ok) {
    const error: ErrorResponse = await response.json();
    throw new Error(error.error.message);
  }

  return response.json();
}

export const taskAPI = {
  list: (completed?: boolean) => {
    const params = completed !== undefined ? `?completed=${completed}` : '';
    return fetchAPI<TaskListResponse>(`/tasks${params}`);
  },

  get: (id: number) => fetchAPI<Task>(`/tasks/${id}`),

  create: (data: TaskCreate) =>
    fetchAPI<Task>('/tasks', {
      method: 'POST',
      body: JSON.stringify(data),
    }),

  update: (id: number, data: TaskUpdate) =>
    fetchAPI<Task>(`/tasks/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    }),

  delete: (id: number) =>
    fetchAPI<{ message: string; task_id: number }>(`/tasks/${id}`, {
      method: 'DELETE',
    }),

  complete: (id: number) =>
    fetchAPI<Task>(`/tasks/${id}/complete`, { method: 'PATCH' }),

  incomplete: (id: number) =>
    fetchAPI<Task>(`/tasks/${id}/incomplete`, { method: 'PATCH' }),
};
```

---

## Component Architecture

### TaskList Component

```
TaskList (Container)
├── FilterTabs (All/Active/Completed)
├── TaskList (ul)
│   └── TaskItem × N
│       ├── Checkbox (toggle completion)
│       ├── TaskContent
│       │   ├── Title
│       │   └── Description (truncated)
│       └── Actions
│           ├── Edit button
│           └── Delete button
└── EmptyState (when no tasks)
```

### TaskForm Component

```
TaskForm (Modal or inline)
├── Input (title, required)
│   └── Character counter (0/500)
├── Textarea (description, optional)
│   └── Character counter (0/5000)
└── Buttons
    ├── Cancel
    └── Save
```

---

## State Management

### useTasks Hook

```typescript
// src/hooks/useTasks.ts
interface UseTasksReturn {
  tasks: Task[];
  loading: boolean;
  error: string | null;
  createTask: (data: TaskCreate) => Promise<void>;
  updateTask: (id: number, data: TaskUpdate) => Promise<void>;
  deleteTask: (id: number) => Promise<void>;
  toggleComplete: (id: number, completed: boolean) => Promise<void>;
  refreshTasks: (filter?: boolean | undefined) => Promise<void>;
}

export function useTasks(): UseTasksReturn {
  // Implementation with useState and taskAPI calls
}
```

---

## Validation Rules

### Title Validation
- Required, 1-500 characters
- Trim whitespace before submission
- Reject empty/whitespace-only
- Show real-time character count

### Description Validation
- Optional, max 5000 characters
- Show real-time character count
- Truncate in list view if > 200 chars

---

## Testing Strategy

### Unit Tests (Vitest)

```typescript
// src/components/TaskForm/TaskForm.test.tsx
describe('TaskForm', () => {
  it('validates required title', () => {
    // Test validation errors
  });

  it('rejects whitespace-only title', () => {
    // Test whitespace trimming
  });

  it('shows character count', () => {
    // Test counter display
  });
});
```

### Integration Tests

```typescript
// src/hooks/useTasks.test.ts
describe('useTasks', () => {
  it('creates task successfully', () => {
    // Test API integration
  });

  it('handles API errors', () => {
    // Test error handling
  });
});
```

### Coverage Target: 70%

---

## Development Workflow

### 1. Setup Phase
- Initialize Next.js project with TypeScript
- Configure ESLint and Prettier
- Set up Vitest with React Testing Library
- Create project structure

### 2. Foundation Phase
- Create TypeScript types from API schemas
- Implement API client (src/lib/api.ts)
- Create custom hooks (useTasks, useTaskForm, useFilter)
- Set up global styles

### 3. Component Phase
- Build UI components (Button, Input, Modal)
- Build TaskList components
- Build TaskForm component
- Build FilterTabs component

### 4. Integration Phase
- Connect components to hooks
- Handle loading and error states
- Implement optimistic updates

### 5. Polish Phase
- Add responsive styles
- Add transitions/animations
- Test UTF-8 support
- Final code review

---

## Environment Variables

```bash
# frontend/.env.example
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

---

## Next Steps

1. Initialize Next.js project: `npx create-next-app@latest frontend`
2. Configure project structure
3. Implement API client
4. Build components
5. Connect to backend API

---

**Plan Ready** | **Ready for Tasks Generation** | **Next Command**: `/sp.tasks --feature frontend`
