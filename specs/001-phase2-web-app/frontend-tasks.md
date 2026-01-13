---
description: "Task breakdown for Phase 2 Frontend implementation"
---

# Tasks: Phase 2 - Frontend Implementation

**Input**: `frontend-spec.md`, `frontend-plan.md`, `contracts/openapi.yaml`
**Prerequisites**: backend/ fully functional ✅

**Organization**: Tasks grouped by development phase for sequential execution

## Format: `[ID] [Story] Description`

- Include exact file paths in descriptions
- Each task is atomic and testable

## Path Conventions

- **Frontend**: `frontend/src/`

---

## Phase 1: Setup

**Purpose**: Initialize Next.js project with TypeScript

- [ ] F001 Create Next.js 14 project in `frontend/` with TypeScript, App Router, and no ESLint (manual setup)
- [ ] F002 Configure `tsconfig.json` with strict mode and path aliases
- [ ] F003 Configure `next.config.js` for frontend development
- [ ] F004 Set up CSS Modules support (default in Next.js)
- [ ] F005 Install Vitest and React Testing Library for testing
- [ ] F006 Create `vitest.config.ts` with React Testing Library setup
- [ ] F007 Create `.env.example` with `NEXT_PUBLIC_API_URL`
- [ ] F008 Create `.gitignore` for frontend (node_modules, .next, etc.)
- [ ] F009 Create `frontend/README.md` with setup instructions

**Checkpoint**: Next.js project runs with `npm run dev`

---

## Phase 2: Foundation

**Purpose**: Core types, API client, and custom hooks

- [ ] F010 Create TypeScript types in `frontend/src/lib/types.ts` matching API schemas
- [ ] F011 Create API client in `frontend/src/lib/api.ts` with all CRUD functions
- [ ] F012 Create error handling utility in `frontend/src/lib/errors.ts`
- [ ] F013 Create utility functions in `frontend/src/lib/utils.ts` (date formatting, truncation)
- [ ] F014 Create `useTasks` hook in `frontend/src/hooks/useTasks.ts` for CRUD operations
- [ ] F015 Create `useTaskForm` hook in `frontend/src/hooks/useTaskForm.ts` for form validation
- [ ] F016 Create `useFilter` hook in `frontend/src/hooks/useFilter.ts` for filter state

**Checkpoint**: API client and hooks work with backend API

---

## Phase 3: UI Components (Reusable)

**Purpose**: Build reusable UI primitives

- [ ] F017 Create Button component in `frontend/src/components/ui/Button.tsx`
- [ ] F018 Create Input component in `frontend/src/components/ui/Input.tsx`
- [ ] F019 Create Textarea component in `frontend/src/components/ui/Textarea.tsx`
- [ ] F020 Create Modal component in `frontend/src/components/ui/Modal.tsx`
- [ ] F021 Create global styles in `frontend/src/app/globals.css`

**Checkpoint**: All UI components render correctly

---

## Phase 4: Task Components

**Purpose**: Build task-specific components

- [ ] F022 Create TaskItem component in `frontend/src/components/TaskList/TaskItem.tsx`
- [ ] F023 Create TaskItem styles in `frontend/src/components/TaskList/TaskItem.module.css`
- [ ] F024 Create TaskList component in `frontend/src/components/TaskList/TaskList.tsx`
- [ ] F025 Create TaskList styles in `frontend/src/components/TaskList/TaskList.module.css`
- [ ] F026 Create EmptyState component in `frontend/src/components/TaskList/EmptyState.tsx`
- [ ] F027 Create TaskForm component in `frontend/src/components/TaskForm/TaskForm.tsx`
- [ ] F028 Create TaskForm styles in `frontend/src/components/TaskForm/TaskForm.module.css`

**Checkpoint**: Task components render with mock data

---

## Phase 5: Filter Components

**Purpose**: Build filter tabs for task status

- [ ] F029 Create FilterTabs component in `frontend/src/components/Filters/FilterTabs.tsx`
- [ ] F030 Create FilterTabs styles in `frontend/src/components/Filters/FilterTabs.module.css`

**Checkpoint**: Filter tabs work and update visible tasks

---

## Phase 6: Main Page Integration

**Purpose**: Connect all components in the main page

- [ ] F031 Create root layout in `frontend/src/app/layout.tsx`
- [ ] F032 Create global styles in `frontend/src/app/globals.css`
- [ ] F033 Create main page in `frontend/src/app/page.tsx`
- [ ] F034 Integrate TaskList, TaskForm, and FilterTabs in main page
- [ ] F035 Connect main page to useTasks hook

**Checkpoint**: Full task management UI functional

---

## Phase 7: Testing

**Purpose**: Ensure code quality with tests

- [ ] F036 Write unit tests for API client (`frontend/src/lib/api.test.ts`)
- [ ] F037 Write unit tests for useTasks hook (`frontend/src/hooks/useTasks.test.ts`)
- [ ] F038 Write unit tests for useTaskForm hook (`frontend/src/hooks/useTaskForm.test.ts`)
- [ ] F039 Write component tests for TaskItem (`frontend/src/components/TaskList/TaskItem.test.tsx`)
- [ ] F040 Write component tests for TaskForm (`frontend/src/components/TaskForm/TaskForm.test.tsx`)
- [ ] F041 Write integration test for main page (`frontend/src/app/page.test.tsx`)

**Checkpoint**: 70% code coverage achieved

---

## Phase 8: Polish

**Purpose**: Final refinements and validation

- [ ] F042 Add responsive styles for mobile/tablet/desktop
- [ ] F043 Add UTF-8 support test (emojis, Arabic, Chinese characters)
- [ ] F044 Add loading states and spinners
- [ ] F045 Add error toasts/notifications
- [ ] F046 Add transitions and animations
- [ ] F047 Verify all user stories work end-to-end
- [ ] F048 Update `frontend/README.md` with API documentation

**Checkpoint**: All user stories working, UI polished

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (F001-F009)**: No dependencies - start immediately
- **Foundation (F010-F016)**: Depends on Setup completion
- **UI Components (F017-F021)**: Depends on Foundation completion
- **Task Components (F022-F028)**: Depends on UI Components completion
- **Filter Components (F029-F030)**: Depends on Foundation completion
- **Main Page (F031-F035)**: Depends on Task + Filter Components completion
- **Testing (F036-F041)**: Depends on Main Page completion
- **Polish (F042-F048)**: Depends on Testing completion

### Sequential Execution Required

All phases MUST complete before next phase begins. Frontend is sequential unlike parallelizable backend tasks.

---

## Task Breakdown Summary

| Phase | Tasks | Description |
|-------|-------|-------------|
| 1. Setup | 9 tasks | Next.js project initialization |
| 2. Foundation | 7 tasks | Types, API client, hooks |
| 3. UI Components | 5 tasks | Reusable UI primitives |
| 4. Task Components | 6 tasks | Task list and form |
| 5. Filters | 2 tasks | Filter tabs |
| 6. Main Page | 5 tasks | Integration |
| 7. Testing | 6 tasks | Unit and integration tests |
| 8. Polish | 7 tasks | Final refinements |
| **Total** | **48 tasks** | Full frontend implementation |

---

## Parallel Opportunities

Within phases:
- **Foundation**: F010 (types), F011 (API), F012 (errors) can run in parallel
- **UI Components**: F017-F020 can run in parallel (different components)
- **Task Components**: F022-F024 can run in parallel (different files)
- **Testing**: All test files can run in parallel after implementation

---

## Implementation Strategy

### MVP First (P1 User Stories)

1. Complete Phase 1: Setup (F001-F009)
2. Complete Phase 2: Foundation (F010-F016)
3. Complete Phase 3: UI Components (F017-F021)
4. Complete Phase 4: Task Components (F022-F028)
5. Complete Phase 5: Filter Components (F029-F030)
6. Complete Phase 6: Main Page (F031-F035)
7. **STOP and VALIDATE**: Test US1, US2, US3

**MVP Delivered**: Users can view, create, and toggle task completion

### Incremental Delivery (P2 User Stories)

1. Complete MVP (Phases 1-6)
2. Add Phase 7: Testing (F036-F041)
3. **VALIDATE**: Test US4 - Can users edit tasks?
4. Add Phase 8 Polish (F042-F048)

**Incremental Delivered**: Full CRUD operations with testing

### Full Feature Set (P3 User Stories)

1. Complete MVP + P2 (Phases 1-8)
2. **VALIDATE**: Test US5 - Can users delete tasks?
3. **VALIDATE**: Test US6 - Can users filter by status?

**Full Delivered**: All user stories + polished UI

---

## Technical Notes

### API Endpoints Consumed

| Method | Endpoint | Task |
|--------|----------|------|
| GET | /api/v1/tasks | F011, F014 |
| POST | /api/v1/tasks | F011, F014 |
| GET | /api/v1/tasks/{id} | F011, F014 |
| PUT | /api/v1/tasks/{id} | F011, F014 |
| DELETE | /api/v1/tasks/{id} | F011, F014 |
| PATCH | /api/v1/tasks/{id}/complete | F011, F014 |
| PATCH | /api/v1/tasks/{id}/incomplete | F011, F014 |

### Validation on Frontend

- Title: 1-500 chars, trim whitespace, reject empty
- Description: 0-5000 chars, optional
- Character counters on form inputs
- Real-time validation feedback

### Error Handling

- API errors displayed as toasts/notifications
- Network errors show retry option
- Loading states during API calls
- Optimistic UI updates where appropriate

---

## Success Criteria

- [ ] All 6 user stories implemented
- [ ] 70% code coverage
- [ ] All tests pass
- [ ] Responsive design works
- [ ] UTF-8 characters display correctly
- [ ] No console errors in development

---

**Frontend Tasks Generation Complete** | **Ready for Implementation**
