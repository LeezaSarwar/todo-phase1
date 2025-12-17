# Todo Console App - Task CRUD Operations

## Feature Overview
- **Name**: Task CRUD Operations
- **Phase**: I
- **Scope**: Console-based task management

## User Stories

### Add Task
- I want to add a task with title
- I want to optionally add description
- I want to see confirmation

### View Tasks
- I want to see all my tasks
- I want to see status (completed/pending)
- I want to see creation time

### Update Task
- I want to update task title
- I want to update description
- I want to see confirmation

### Delete Task
- I want to delete a task by ID
- I want confirmation prompt
- I want to see error if ID invalid

### Mark Complete
- I want to toggle task status
- I want to see which status it changed to

## Acceptance Criteria

### Add Task Criteria:
- Title: 1-200 chars, required, trimmed
- Description: optional, max 1000 chars
- Auto-generate unique ID
- Set completed = False
- Record created_at timestamp
- Show: "✓ Task added successfully! [ID: X]"

### View Tasks Criteria:
- Empty list: "No tasks yet. Add one to get started!"
- Format: [ID] STATUS Title (Created: timestamp)
- STATUS: ✓ for completed, ⬜ for pending
- Show description below if present

### Update Task Criteria:
- Prompt for ID
- Prompt for new title (Enter to skip)
- Prompt for new description (Enter to skip)
- At least one field must change
- Update updated_at timestamp
- Show: "✓ Task X updated successfully!"

### Delete Task Criteria:
- Prompt for ID
- Confirm: "Delete 'Title'? (y/n): "
- Remove only if user types 'y'
- Show: "✓ Task X deleted successfully!"

### Mark Complete Criteria:
- Prompt for ID
- Toggle status (pending ↔ completed)
- Update updated_at
- Show: "✓ Task X marked as [status]!"

## Validation Rules

### Title:
- Required (cannot be empty)
- 1-200 characters
- Whitespace trimmed
- Error: "Error: Title must be 1-200 characters"

### Description:
- Optional
- Max 1000 characters
- Empty becomes None
- Error: "Error: Description cannot exceed 1000 characters"

### Task ID:
- Must be positive integer
- Must exist in list
- Error: "Error: Task [ID] not found"

## Error Handling
List all error cases:
- Invalid menu choice
- Empty title
- Title too long
- Description too long
- Task ID not found
- Non-numeric ID
- No fields to update

## Out of Scope
NOT included in Phase I:
- Persistent storage
- Task filtering
- Task priorities
- Due dates
- Search functionality