# Quickstart Guide - Todo Console App

## Getting Started

### Prerequisites
- Python 3.13 or higher
- No external dependencies required

### Setup
1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed (`python --version`)

### Running the Application
```bash
python src/main.py
```

## Basic Usage

### Menu Options
Once you run the application, you'll see a menu with the following options:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Exit

### Adding a Task
1. Select "Add Task" from the menu
2. Enter the task title (1-200 characters)
3. Optionally enter a description (max 1000 characters)
4. The system will confirm with "✓ Task added successfully! [ID: X]"

### Viewing Tasks
1. Select "View Tasks" from the menu
2. All tasks will be displayed in the format: [ID] STATUS Title (Created: timestamp)
   - STATUS: ✓ for completed, ⬜ for pending
   - If no tasks exist, it will show "No tasks yet. Add one to get started!"

### Updating a Task
1. Select "Update Task" from the menu
2. Enter the task ID to update
3. Enter a new title (or press Enter to skip)
4. Enter a new description (or press Enter to skip)
5. The system will confirm with "✓ Task X updated successfully!"

### Deleting a Task
1. Select "Delete Task" from the menu
2. Enter the task ID to delete
3. Confirm with "y" when prompted "Delete 'Title'? (y/n): "
4. The system will confirm with "✓ Task X deleted successfully!"

### Marking a Task as Complete
1. Select "Mark Complete" from the menu
2. Enter the task ID to toggle
3. The system will confirm with "✓ Task X marked as [status]!"

## Testing the Application

### Manual Testing Scenarios

#### Add Task
- **Valid input**: Add a task with valid title and optional description
- **Invalid title**: Try adding a task with an empty title or title > 200 characters
- **Long description**: Add a task with a description close to 1000 characters
- **Edge case**: Add a task with minimal title (1 character)

#### View Tasks
- **Empty list**: When no tasks exist, verify message "No tasks yet. Add one to get started!"
- **Multiple tasks**: Add several tasks and verify they display correctly with proper formatting
- **Status display**: Add tasks and mark some as complete to verify status symbols

#### Update Task
- **Valid update**: Update both title and description
- **Partial update**: Update only title or only description
- **Skip update**: Press Enter for both title and description to skip
- **Invalid ID**: Try updating with non-existent task ID
- **Invalid inputs**: Try updating with invalid title/description

#### Delete Task
- **Valid deletion**: Delete an existing task and confirm
- **Invalid ID**: Try deleting with non-existent task ID
- **Cancel deletion**: Enter 'n' when prompted to confirm deletion

#### Mark Complete
- **Toggle status**: Mark a pending task as complete and vice versa
- **Invalid ID**: Try marking complete with non-existent task ID
- **Verify change**: Ensure the status icon changes in the display

#### Error Handling
- **Invalid menu choice**: Enter invalid menu options and verify error message
- **Non-numeric ID**: Enter non-numeric IDs where numeric input is expected
- **Retry behavior**: After errors, verify that the application allows retry without crashing

## Development Notes

### File Structure
```
src/
main.py          # Menu and UI
task_manager.py  # CRUD operations
models.py        # Task dataclass
utils.py         # Validation helpers
```

### Type Hints and Validation
All functions include type hints as required by the constitution. Validation functions are located in utils.py and are used to ensure data integrity.

### Error Messages
- Error messages are prefixed with "Error: " as specified in UI standards
- Success messages include checkmark ✓ symbol
- Confirmation prompts end with " (y/n): "

### Code Standards
- All functions include docstrings
- Functions are under 50 lines where possible
- Snake_case naming convention is used