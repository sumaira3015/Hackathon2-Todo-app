# Frontend Specification: Phase 2 Todo Web Application

**Feature Branch**: `001-phase2-web-app`
**Created**: 2026-01-09
**Status**: Draft
**Input**: Frontend integration for completed backend API

## User Scenarios & Testing

### User Story 1 - View Task List (Priority: P1)

As a user, I want to see all my tasks in a list so that I can track what I need to do.

**Why this priority**: Core functionality - without seeing tasks, nothing else matters

**Independent Test**: Navigate to home page, verify empty state or task list displayed

**Acceptance Scenarios**:

1. **Given** no tasks exist, **When** user visits the page, **Then** show empty state with "Add your first task" message
2. **Given** tasks exist, **When** user visits the page, **Then** show all tasks ordered by newest first
3. **Given** tasks exist with different completion statuses, **When** user visits the page, **Then** show all tasks with visual indicator of completion status
4. **Given** user has many tasks, **When** page loads, **Then** tasks display with title, description, and completion toggle

---

### User Story 2 - Create Task (Priority: P1)

As a user, I want to add new tasks with a title and optional description so that I can capture things I need to do.

**Why this priority**: Core functionality - users need to add tasks to use the app

**Independent Test**: Fill task form and submit, verify task appears in list

**Acceptance Scenarios**:

1. **Given** user is on the task list page, **When** user fills title and clicks "Add Task", **Then** task appears in the list with completed=false
2. **Given** user fills title and description, **When** user submits, **Then** both title and description are saved
3. **Given** user submits empty title, **When** form validation runs, **Then** show error message
4. **Given** user submits title > 500 chars, **When** form validation runs, **Then** show character count warning

---

### User Story 3 - Toggle Task Completion (Priority: P1)

As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

**Why this priority**: Core functionality - users need to mark tasks done

**Independent Test**: Click completion toggle, verify task state changes

**Acceptance Scenarios**:

1. **Given** a task is incomplete, **When** user clicks the checkbox, **Then** task shows as complete with visual indication
2. **Given** a task is complete, **When** user clicks the checkbox, **Then** task shows as incomplete
3. **Given** user toggles completion, **When** API responds, **Then** update the task in the list
4. **Given** API fails, **When** user toggles, **Then** show error and revert UI state

---

### User Story 4 - Edit Task (Priority: P2)

As a user, I want to update task title or description so that I can fix mistakes or add more details.

**Why this priority**: Common usability feature - users need to correct errors

**Independent Test**: Edit task, verify changes persist

**Acceptance Scenarios**:

1. **Given** a task exists, **When** user clicks edit, **Then** show edit form with current values
2. **Given** user changes title, **When** saves, **Then** task updates in the list
3. **Given** user clears title, **When** saves, **Then** show validation error
4. **Given** user cancels edit, **When** clicks cancel, **Then** discard changes

---

### User Story 5 - Delete Task (Priority: P2)

As a user, I want to remove tasks so that I can clean up completed or unwanted items.

**Why this priority**: Common usability feature - prevents list clutter

**Independent Test**: Delete task, verify task removed from list

**Acceptance Scenarios**:

1. **Given** a task exists, **When** user clicks delete, **Then** task is removed from the list
2. **Given** user confirms deletion, **When** deletes, **Then** task removed from database
3. **Given** API fails, **When** user deletes, **Then** show error and keep task in list

---

### User Story 6 - Filter Tasks by Status (Priority: P3)

As a user, I want to filter tasks by completed/incomplete status so that I can focus on what matters.

**Why this priority**: Convenience feature - helps with large task lists

**Independent Test**: Click filter tabs, verify only matching tasks shown

**Acceptance Scenarios**:

1. **Given** user clicks "All" filter, **When** filter applied, **Then** show all tasks
2. **Given** user clicks "Active" filter, **When** filter applied, **Then** show only incomplete tasks
3. **Given** user clicks "Completed" filter, **When** filter applied, **Then** show only complete tasks

---

### Edge Cases

- Empty or whitespace-only title rejected with user-friendly error
- Title exceeding 500 characters shows character counter
- Description exceeding 5000 characters shows warning
- Network errors show retry option
- Loading states during API calls
- Empty task list shows helpful empty state
- Long descriptions truncated with "Show more" option
- Timestamps displayed in local timezone
- UTF-8 characters (emojis, Arabic, Chinese) display correctly

## Requirements

### Functional Requirements

- **FR-F001**: System MUST display task list with title, description, completion status
- **FR-F002**: System MUST allow creating tasks via form with title (required) and description (optional)
- **FR-F003**: System MUST validate title length (1-500 chars) before API submission
- **FR-F004**: System MUST allow toggling task completion status
- **FR-F005**: System MUST allow editing task title and description
- **FR-F006**: System MUST allow deleting tasks with confirmation
- **FR-F007**: System MUST filter tasks by completion status (All/Active/Completed)
- **FR-F008**: System MUST handle API errors gracefully with user feedback
- **FR-F009**: System MUST show loading states during data fetching
- **FR-F010**: System MUST support UTF-8 characters (emojis, international text)

### Key Entities

- **Task**: { id, title, description, completed, created_at, updated_at }
- **TaskCreateRequest**: { title, description? }
- **TaskUpdateRequest**: { title?, description?, completed? }
- **TaskListResponse**: { tasks: Task[], total: number }
- **ErrorResponse**: { error: { code, message, details } }

## UI/UX Requirements

- Responsive design (mobile and desktop)
- Clean, minimal interface
- Visual distinction between complete/incomplete tasks
- Smooth transitions for state changes
- Accessible keyboard navigation
- Clear error messages
- Empty state guidance

## Success Criteria

- **SC-F001**: Users can view, create, edit, complete, and delete tasks
- **SC-F002**: All API interactions complete within 2 seconds
- **SC-F003**: Page loads with initial data within 3 seconds
- **SC-F004**: Form validation prevents invalid submissions
- **SC-F005**: Error states are clear and actionable

## Technology Constraints

Per constitution and research:
- Next.js 14+ with App Router
- TypeScript 5.0+ with strict mode
- CSS Modules or TailwindCSS
- Fetch API for backend communication
- Vitest + React Testing Library for testing
- 70% minimum code coverage
