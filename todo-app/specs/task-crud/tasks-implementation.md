---
description: "Atomic tasks for Todo Console App implementation"
---

# Tasks: Todo Console App Implementation

**Input**: Design documents from `/specs/[task-crud]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, architecture.md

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

- [x] T001 Setup Project Structure - Create directories: src/, specs/, specs/features/ - Create empty __init__.py - Create README.md - Setup .gitignore

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T002 [P] Create Task Model - Create src/models.py - Define Task dataclass - Add all 6 fields with types - Add to_display_string() method
- [x] T003 [P] Create Validation Utils - Create src/utils.py - Implement validate_title() - Implement validate_description() - Implement format_task_display() - Implement get_status_icon() - Implement confirm_action()
- [x] T004 Create Task Manager - Create src/task_manager.py - Initialize _tasks list and _next_id - Implement create_task() - Implement get_all_tasks() - Implement get_task_by_id() - Implement update_task() - Implement delete_task() - Implement toggle_task_status()

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to add a task with title and optional description, with confirmation message

**Independent Test**: User can add a task via menu and see a success message with the task ID

### Implementation for User Story 1

- [x] T005 Create UI - Menu & Loop - Create src/main.py - Implement display_menu() - Implement get_user_choice() - Implement main() with loop
- [x] T006 [US1] Create UI - Add Task Handler - Implement handle_add_task() in main.py - Prompt for title - Prompt for description - Call create_task() - Display confirmation

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P2)

**Goal**: Display all tasks with status, title and creation time

**Independent Test**: User can view all tasks, including status symbols and timestamps

### Implementation for User Story 2

- [x] T007 [US2] Create UI - View Tasks Handler - Implement handle_view_tasks() in main.py - Get all tasks - Display empty message if needed - Format and display each task

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P3)

**Goal**: Allow users to update task title and description with confirmation

**Independent Test**: User can update task fields with success confirmation

### Implementation for User Story 3

- [x] T008 [US3] Create UI - Update Task Handler - Implement handle_update_task() in main.py - Prompt for ID - Check task exists - Prompt for new title/description - Call update_task() - Display confirmation

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P4)

**Goal**: Allow users to delete a task by ID with confirmation prompt

**Independent Test**: User can delete a task with confirmation and see success message

### Implementation for User Story 4

- [x] T009 [US4] Create UI - Delete Task Handler - Implement handle_delete_task() in main.py - Prompt for ID - Check task exists - Confirm deletion - Call delete_task() - Display confirmation

**Checkpoint**: At this point, User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Mark Complete (Priority: P5)

**Goal**: Allow users to toggle task status between completed/pending

**Independent Test**: User can select a task ID and toggle its completion status with confirmation

### Implementation for User Story 5

- [x] T010 [US5] Create UI - Mark Complete Handler - Implement handle_mark_complete() in main.py - Prompt for ID - Check task exists - Call toggle_task_status() - Display confirmation

**Checkpoint**: At this point, all user stories 1-5 should be independently functional

---

## Phase 8: Error Handling & Polish

**Purpose**: Improvements that affect multiple user stories

- [x] T011 Add Error Handling - Add try-except to all handlers - Display user-friendly error messages - Allow retry without crash
- [x] T012 Manual Testing - Test all 5 features - Test valid inputs - Test invalid inputs - Test edge cases - Fix any bugs found

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Task Dependencies

- **T002**: No dependencies
- **T003**: Depends on T002
- **T004**: Depends on T002, T003
- **T005**: Depends on T004
- **T006**: Depends on T005 [US1]
- **T007**: Depends on T005 [US2]
- **T008**: Depends on T005 [US3]
- **T009**: Depends on T005 [US4]
- **T010**: Depends on T005 [US5]
- **T011**: Depends on T006 through T010
- **T012**: Depends on T011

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
Task: "Create UI - Menu & Loop"
Task: "Create UI - Add Task Handler"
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
7. Add Error Handling → Test all features again
8. Manual testing and bug fixes
9. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Phase 8 and 9: Team works together on error handling and testing

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Each task follows the constitution requirements for type hints, docstrings, etc.