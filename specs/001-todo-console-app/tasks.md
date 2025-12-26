---

description: "Task list for Todo In-Memory Python Console App implementation"
---

# Tasks: Todo Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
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

- [X] T001 Create project structure per implementation plan in src/, tests/
- [X] T002 [P] Initialize Python project with pyproject.toml/pyproject.toml and basic configuration
- [X] T003 [P] Configure linting and formatting tools (flake8, black, mypy) in pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Create Task dataclass model in src/models/task.py based on data-model.md
- [X] T005 [P] Create in-memory task storage manager in src/models/storage.py based on data-model.md
- [X] T006 [P] Create base service layer for task operations in src/services/task_service.py
- [X] T007 Create error handling module in src/exceptions.py with custom exceptions
- [X] T008 Create main CLI entry point in src/main.py with basic argument parsing
- [ ] T009 [P] Create unit tests for Task model in tests/unit/test_task.py
- [ ] T010 [P] Create unit tests for storage manager in tests/unit/test_storage.py
- [ ] T011 [P] Create unit tests for task service in tests/unit/test_task_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and optional description to in-memory storage

**Independent Test**: Can be fully tested by entering task details and verifying the task appears in the list with a unique ID and correct information.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T012 [P] [US1] Create contract test for add command in tests/contract/test_add_command.py
- [ ] T013 [P] [US1] Create integration test for add user journey in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T014 [US1] Implement add task functionality in src/services/task_service.py
- [X] T015 [US1] Implement add command handler in src/cli/commands.py
- [X] T016 [US1] Add validation for task title uniqueness in src/models/task.py
- [X] T017 [US1] Add CLI argument parsing for add command in src/main.py
- [X] T018 [US1] Add success and error response formatting for add command

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to see all tasks at a glance with ID, title, description, and completion status in order added

**Independent Test**: Can be fully tested by adding tasks and verifying they appear in the correct order with all required information.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Create contract test for list command in tests/contract/test_list_command.py
- [ ] T020 [P] [US2] Create integration test for list user journey in tests/integration/test_list_tasks.py

### Implementation for User Story 2

- [X] T021 [US2] Implement get all tasks functionality in src/services/task_service.py
- [X] T022 [US2] Implement list command handler in src/cli/commands.py
- [X] T023 [US2] Add CLI argument parsing for list command in src/main.py
- [X] T024 [US2] Add success and error response formatting for list command
- [X] T025 [US2] Add JSON output formatting for task list in src/cli/formatters.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to modify existing task's title or description by providing task ID and new details

**Independent Test**: Can be fully tested by updating a task and verifying the changes are reflected when viewing the task list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US3] Create contract test for update command in tests/contract/test_update_command.py
- [ ] T027 [P] [US3] Create integration test for update user journey in tests/integration/test_update_task.py

### Implementation for User Story 3

- [X] T028 [US3] Implement update task functionality in src/services/task_service.py
- [X] T029 [US3] Implement update command handler in src/cli/commands.py
- [X] T030 [US3] Add CLI argument parsing for update command in src/main.py
- [X] T031 [US3] Add validation to prevent empty title during update in src/models/task.py
- [X] T032 [US3] Add success and error response formatting for update command

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to remove completed or unwanted tasks from their list by providing task ID

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US4] Create contract test for delete command in tests/contract/test_delete_command.py
- [ ] T034 [P] [US4] Create integration test for delete user journey in tests/integration/test_delete_task.py

### Implementation for User Story 4

- [X] T035 [US4] Implement delete task functionality in src/services/task_service.py
- [X] T036 [US4] Implement delete command handler in src/cli/commands.py
- [X] T037 [US4] Add CLI argument parsing for delete command in src/main.py
- [X] T038 [US4] Add confirmation prompt for deleting completed tasks in src/cli/commands.py
- [X] T039 [US4] Add success and error response formatting for delete command

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as completed or mark them as incomplete again by providing task ID

**Independent Test**: Can be fully tested by toggling a task's status and verifying the change is reflected when viewing the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚟️

- [ ] T040 [P] [US5] Create contract test for complete command in tests/contract/test_complete_command.py
- [ ] T041 [P] [US5] Create contract test for incomplete command in tests/contract/test_incomplete_command.py
- [ ] T042 [P] [US5] Create integration test for toggle status user journey in tests/integration/test_toggle_status.py

### Implementation for User Story 5

- [X] T043 [US5] Implement toggle task status functionality in src/services/task_service.py
- [X] T044 [US5] Implement complete command handler in src/cli/commands.py
- [X] T045 [US5] Implement incomplete command handler in src/cli/commands.py
- [X] T046 [US5] Add CLI argument parsing for complete/incomplete commands in src/main.py
- [X] T047 [US5] Add success and error response formatting for complete/incomplete commands

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T048 [P] Add comprehensive documentation in docs/
- [X] T049 Code cleanup and refactoring across all modules
- [X] T050 Add logging infrastructure in src/logging_config.py
- [ ] T051 [P] Additional unit tests in tests/unit/ for edge cases
- [X] T052 Update README.md with setup and usage instructions
- [X] T053 Run quickstart.md validation to ensure all commands work as expected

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Create contract test for add command in tests/contract/test_add_command.py"
Task: "Create integration test for add user journey in tests/integration/test_add_task.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Implement add task functionality in src/services/task_service.py"
Task: "Implement add command handler in src/cli/commands.py"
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
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## Constitution Alignment

All tasks must align with the Todo In-Memory Python Console App Constitution:

- Spec-driven development approach (Principle I): Tasks derived from specifications
- Clean code architecture (Principle II): Tasks should promote separation of concerns
- Test-first approach (Principle III): Test-related tasks prioritized early in implementation
- Memory-only storage (Phase I) (Principle IV): No database-related tasks for Phase I
- Python best practices (Principle V): Tasks should ensure PEP 8, type hints, proper error handling
- Console user experience (Principle VI): UI tasks should focus on intuitive command-line interface