---
id: 1
title: "Generate Task CRUD Tasks"
stage: tasks
date_iso: "2025-12-16"
surface: "agent"
model: "default"
feature: "task-crud"
branch: "main"
user: "user"
command: "/sp.tasks"
labels:
  - "tasks"
  - "todo-app"
  - "crud"
  - "specification"
links:
  spec: "specs/task-crud/spec.md"
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "specs/task-crud/spec.md"
  - "specs/task-crud/plan.md"
  - "specs/task-crud/tasks.md"
  - "history/prompts/task-crud/1-generate-task-crud-tasks.tasks.prompt.md"
tests_yaml: []
prompt_text: |
  /sp.tasks
  Context for task generation: Create a feature specification file for the Todo Console App. Reference the constitution: @AGENTS.md ## Specification Requirements Create specs/features/task-crud.md with: ### 1. Feature Overview - Name: Task CRUD Operations - Phase: I - Scope: Console-based task management ### 2. User Stories Write stories for 5 features: **Add Task** - I want to add a task with title - I want to optionally add description - I want to see confirmation **View Tasks** - I want to see all my tasks - I want to see status (completed/pending) - I want to see creation time **Update Task** - I want to update task title - I want to update description - I want to see confirmation **Delete Task** - I want to delete a task by ID - I want confirmation prompt - I want to see error if ID invalid **Mark Complete** - I want to toggle task status - I want to see which status it changed to ### 3. Acceptance Criteria For each feature, define: - Input requirements - Validation rules - Success messages - Error messages - Display format **Add Task Criteria:** - Title: 1-200 chars, required, trimmed - Description: optional, max 1000 chars - Auto-generate unique ID - Set completed = False - Record created_at timestamp - Show: "✓ Task added successfully! [ID: X]" **View Tasks Criteria:** - Empty list: "No tasks yet. Add one to get started!" - Format: [ID] STATUS Title (Created: timestamp) - STATUS: ✓ for completed, ⬜ for pending - Show description below if present **Update Task Criteria:** - Prompt for ID - Prompt for new title (Enter to skip) - Prompt for new description (Enter to skip) - At least one field must change - Update updated_at timestamp - Show: "✓ Task X updated successfully!" **Delete Task Criteria:** - Prompt for ID - Confirm: "Delete 'Title'? (y/n): " - Remove only if user types 'y' - Show: "✓ Task X deleted successfully!" **Mark Complete Criteria:** - Prompt for ID - Toggle status (pending ↔ completed) - Update updated_at - Show: "✓ Task X marked as [status]!" ### 4. Validation Rules **Title:** - Required (cannot be empty) - 1-200 characters - Whitespace trimmed - Error: "Error: Title must be 1-200 characters" **Description:** - Optional - Max 1000 characters - Empty becomes None - Error: "Error: Description cannot exceed 1000 characters" **Task ID:** - Must be positive integer - Must exist in list - Error: "Error: Task [ID] not found" ### 5. Error Handling List all error cases: - Invalid menu choice - Empty title - Title too long - Description too long - Task ID not found - Non-numeric ID - No fields to update ### 6. Out of Scope NOT included in Phase I: - Persistent storage - Task filtering - Task priorities - Due dates - Search functionality Format as detailed Markdown with clear sections.

  The tasks.md should be immediately executable - each task must be specific enough that an LLM can complete it without additional context.
response_text: |
  Generated the tasks.md file for the Todo Console App Task CRUD Operations based on the provided specification and plan. The file includes:

  - 7 phases: Setup, Foundational, and 5 user stories (Add, View, Mark Complete, Update, Delete), plus a Polish phase
  - 39 specific tasks with proper formatting (ID, story labels, file paths)
  - Tasks organized by user story for independent implementation and testing
  - Dependencies and execution order clearly defined
  - Parallel execution opportunities identified
  - Implementation strategy focusing on MVP first approach
outcome: "Successfully created tasks.md file with 39 specific tasks organized by user story for the Todo Console App CRUD operations."
evaluation: "The tasks.md file has been created with all required sections and follows the template structure. Tasks are organized by user story for independent implementation and testing. Each task follows the required checklist format with specific file paths and clear descriptions."
---
