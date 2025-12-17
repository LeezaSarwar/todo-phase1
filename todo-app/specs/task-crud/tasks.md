---
description: "Task list for Todo Console App Task CRUD Operations"
---

# Tasks: Todo Console App - Task CRUD Operations

**Input**: Design documents from `/specs/[task-crud]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan (src/, main.py, task_manager.py, models.py, utils.py)
- [ ] T002 [P] Initialize Python project with proper configuration
- [ ] T003 [P] Setup project documentation files

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Task dataclass in src/models.py with id, title, description, completed, created_at, updated_at
- [ ] T005 Create validation functions in src/utils.py for title, description, and ID validation
- [ ] T006 Create empty task storage mechanism in src/task_manager.py
- [ ] T007 Setup main application structure in src/main.py with basic menu

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to add a task with title and optional description, with confirmation message

**Independent Test**: User can add a task via menu and see a success message with the task ID

### Implementation for User Story 1

- [ ] T008 [P] [US1] Implement add_task function in src/task_manager.py with validation and ID auto-generation
- [ ] T009 [US1] Create add_task UI flow in src/main.py with input prompts and success/error messages
- [ ] T010 [US1] Add datetime handling for created_at timestamp in add_task function
- [ ] T011 [US1] Test add task functionality with valid inputs
- [ ] T012 [US1] Test add task functionality with invalid inputs

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P2)

**Goal**: Display all tasks with status, title and creation time

**Independent Test**: User can view all tasks, including status symbols and timestamps

### Implementation for User Story 2

- [ ] T013 [P] [US2] Implement get_all_tasks function in src/task_manager.py
- [ ] T014 [US2] Create view_tasks UI flow in src/main.py with formatted display
- [ ] T015 [US2] Format display to show [ID] STATUS Title (Created: timestamp) with ✓/⬜ symbols
- [ ] T016 [US2] Handle empty task list case with "No tasks yet. Add one to get started!" message
- [ ] T017 [US2] Test view tasks functionality with various scenarios

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Complete (Priority: P3)

**Goal**: Allow users to toggle task status between completed/pending

**Independent Test**: User can select a task ID and toggle its completion status with confirmation

### Implementation for User Story 3

- [ ] T018 [P] [US3] Implement toggle_task_status function in src/task_manager.py with validation
- [ ] T019 [US3] Create mark_complete UI flow in src/main.py with ID prompt and status toggle
- [ ] T020 [US3] Update updated_at timestamp when task status changes
- [ ] T021 [US3] Show appropriate success message: "✓ Task X marked as [status]!"
- [ ] T022 [US3] Test mark complete functionality with valid and invalid inputs

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task (Priority: P4)

**Goal**: Allow users to update task title and description with confirmation

**Independent Test**: User can update task fields with success confirmation

### Implementation for User Story 4

- [ ] T023 [P] [US4] Implement update_task function in src/task_manager.py with validation and field checks
- [ ] T024 [US4] Create update_task UI flow in src/main.py with ID prompt and field updates
- [ ] T025 [US4] Handle update logic so Enter to skip means no change to that field
- [ ] T026 [US4] Update updated_at timestamp when task is modified
- [ ] T027 [US4] Show appropriate success message: "✓ Task X updated successfully!"
- [ ] T028 [US4] Test update functionality with various scenarios (title only, description only, both)

**Checkpoint**: At this point, all user stories 1-4 should be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: Allow users to delete a task by ID with confirmation prompt

**Independent Test**: User can delete a task with confirmation and see success message

### Implementation for User Story 5

- [ ] T029 [P] [US5] Implement delete_task function in src/task_manager.py with validation and confirmation
- [ ] T030 [US5] Create delete_task UI flow in src/main.py with ID prompt and confirmation message
- [ ] T031 [US5] Format confirmation prompt: "Delete 'Title'? (y/n): "
- [ ] T032 [US5] Show appropriate success message: "✓ Task X deleted successfully!"
- [ ] T033 [US5] Test delete functionality with valid and invalid inputs

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T034 [P] Add comprehensive docstrings to all functions in src/
- [ ] T035 Add type hints to all functions following constitution requirements
- [ ] T036 [P] Add error handling for all user inputs and edge cases
- [ ] T037 Improve UI consistency across all menu options
- [ ] T038 Add comprehensive documentation in README.md
- [ ] T039 Run complete application validation with all features

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1-3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1-4 but should be independently testable

### Within Each User Story

- Core implementation before UI integration
- Validation before success/error messages
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models and utilities within foundational phase marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tasks for User Story 1 together:
Task: "Implement add_task function in src/task_manager.py with validation and ID auto-generation"
Task: "Create add_task UI flow in src/main.py with input prompts and success/error messages"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Each task follows the constitution requirements for type hints, docstrings, etc.