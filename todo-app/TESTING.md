# Manual Testing Guide - Todo Console App

## Testing Instructions

This guide provides all the necessary steps to manually test the Todo Console App according to the specifications.

## Prerequisites

- Python 3.13+ installed
- All source code files from the `src/` directory

## Test Cases

### 1. Add Task Feature
- **Valid Input Test**:
  - Run the application: `python src/main.py`
  - Select option 1 (Add Task)
  - Enter a title between 1-200 characters (e.g., "My first task")
  - Enter an optional description up to 1000 characters (or press Enter to skip)
  - Confirm that the success message "✓ Task added successfully! [ID: X]" is displayed
  - Verify the task appears when viewing tasks

- **Invalid Title Test**:
  - Select option 1 (Add Task)
  - Enter an empty title
  - Confirm error message: "Error: Title cannot be empty"
  - Enter a title longer than 200 characters
  - Confirm error message: "Error: Title must be 1-200 characters"

- **Edge Case Test**:
  - Add a task with minimal title (1 character)
  - Add a task with maximum title length (200 characters)
  - Add tasks with special characters in title/description

### 2. View Tasks Feature
- **Empty List Test**:
  - Start the application fresh (no tasks added)
  - Select option 2 (View Tasks)
  - Confirm message: "No tasks yet. Add one to get started!"

- **Multiple Tasks Test**:
  - Add several tasks with different titles and descriptions
  - Select option 2 (View Tasks)
  - Verify all tasks are displayed in ID order
  - Verify format: "[ID] STATUS Title (Created: timestamp)"
  - Verify status icons: ✓ for completed, ⬜ for pending
  - Verify descriptions appear below tasks when present

### 3. Update Task Feature
- **Valid Update Test**:
  - Add a task first
  - Select option 3 (Update Task)
  - Enter the task's ID
  - Enter a new title (or press Enter to skip)
  - Enter a new description (or press Enter to skip)
  - Confirm success message: "✓ Task X updated successfully!"

- **Invalid ID Test**:
  - Select option 3 (Update Task)
  - Enter a non-existent task ID
  - Confirm error message: "Error: Task X not found"

- **Non-numeric ID Test**:
  - Select option 3 (Update Task)
  - Enter non-numeric input (e.g., "abc")
  - Confirm error message: "Error: Task ID must be a positive integer"

### 4. Delete Task Feature
- **Valid Deletion Test**:
  - Add a task first
  - Select option 4 (Delete Task)
  - Enter the task's ID
  - Confirm the confirmation prompt appears: "Delete 'Title'? (y/n): "
  - Type 'y' to confirm
  - Confirm success message: "✓ Task X deleted successfully!"
  - Verify task no longer appears in the list

- **Cancel Deletion Test**:
  - Add a task first
  - Select option 4 (Delete Task)
  - Enter the task's ID
  - Confirm the confirmation prompt appears
  - Type 'n' to cancel
  - Confirm message: "Deletion cancelled."

- **Invalid ID Test**:
  - Select option 4 (Delete Task)
  - Enter a non-existent task ID
  - Confirm error message: "Error: Task X not found"

- **Non-numeric ID Test**:
  - Select option 4 (Delete Task)
  - Enter non-numeric input (e.g., "abc")
  - Confirm error message: "Error: Task ID must be a positive integer"

### 5. Mark Complete Feature
- **Toggle Status Test**:
  - Add a task first
  - Select option 5 (Mark Complete)
  - Enter the task's ID
  - Confirm success message: "✓ Task X marked as [status]!" (status will be "completed" or "pending")
  - Verify status icon changes when viewing tasks

- **Invalid ID Test**:
  - Select option 5 (Mark Complete)
  - Enter a non-existent task ID
  - Confirm error message: "Error: Task X not found"

- **Non-numeric ID Test**:
  - Select option 5 (Mark Complete)
  - Enter non-numeric input (e.g., "abc")
  - Confirm error message: "Error: Task ID must be a positive integer"

### 6. Error Handling Tests
- **Invalid Menu Choice**:
  - Enter number outside 1-6 range
  - Confirm error message: "Error: Invalid menu choice. Please select 1-6."
  - Application should continue running

- **Keyboard Interrupt**:
  - Press Ctrl+C during operation
  - Confirm application exits gracefully

## Expected Results

All test cases should behave as specified in the requirements:
- Success messages should include the ✓ symbol
- Error messages should be prefixed with "Error: "
- Confirmation prompts should end with " (y/n): "
- Application should not crash on invalid inputs
- All features should work independently