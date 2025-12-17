# Todo Console App - Technical Architecture Plan

## Architecture Overview
- **System type**: Console application
- **Storage**: In-memory Python list
- **Pattern**: Layered architecture
- **Components**: UI, Business Logic, Data Model, Utils
- **Technology stack**: Python 3.13+ with standard library only

## Component Breakdown

### Component 1: UI Layer (main.py)
Functions needed:
- `display_menu()` - Show menu options
- `get_user_choice()` - Get and validate user input
- `handle_add_task()` - Add task flow
- `handle_view_tasks()` - Display all tasks
- `handle_update_task()` - Update task flow
- `handle_delete_task()` - Delete task flow
- `handle_mark_complete()` - Toggle status flow
- `main()` - Main program loop

### Component 2: Business Logic (task_manager.py)
Functions needed:
- `create_task(title: str, description: str | None = None) -> Task` - Create a new task
- `get_all_tasks() -> list[Task]` - Get all tasks
- `get_task_by_id(id: int) -> Task | None` - Find task by ID
- `update_task(id: int, title: str | None = None, description: str | None = None) -> Task | None` - Update task
- `delete_task(id: int) -> bool` - Delete task by ID
- `toggle_task_status(id: int) -> Task | None` - Toggle task completion status

**State management:**
- `_tasks: list[Task] = []` - In-memory storage for tasks
- `_next_id: int = 1` - Auto-incrementing ID counter

### Component 3: Data Model (models.py)
- `Task` dataclass with id, title, description, completed, created_at, updated_at fields
- `to_display_string()` method for formatted output

### Component 4: Utilities (utils.py)
- `validate_title(title: str) -> str` - Validate and process title
- `validate_description(desc: str | None) -> str | None` - Validate and process description
- `format_task_display(task: Task) -> str` - Format task for display
- `get_status_icon(completed: bool) -> str` - Get status symbol (✓ or ⬜)
- `confirm_action(prompt: str) -> bool` - Get user confirmation

## Data Flow

### Add Task:
```
User input → validate_title() → create_task() → Task object → Add to list → Confirm
```

### View Tasks:
```
User input → get_all_tasks() → Format each task → Display
```

### Update Task:
```
User input → get_task_by_id() → Validate → update_task() → Confirm
```

### Delete Task:
```
User input → get_task_by_id() → Confirm prompt → delete_task() → Confirm
```

### Mark Complete:
```
User input → get_task_by_id() → toggle_task_status() → Confirm
```

## Module Dependencies
```
models.py (no imports)
↑
utils.py (imports models)
↑
task_manager.py (imports models, utils)
↑
main.py (imports all)
```

## Error Handling Strategy
- Validation layer raises `ValueError` for invalid input
- Business logic returns `None` for not found cases
- UI layer catches errors and displays user-friendly messages
- Allow retry without crashing the application

## Function Signatures

### models.py
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """Represents a task in the todo app."""
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
    
    def to_display_string(self) -> str:
        """
        Format the task for display purposes.
        
        Returns:
            Formatted string representation of the task
        """
        # Implementation here
        pass
```

### task_manager.py
```python
from typing import List, Optional
from datetime import datetime
from models import Task

_tasks: List[Task] = []
_next_id: int = 1

def create_task(title: str, description: str | None = None) -> Task:
    """
    Create a new task.
    
    Args:
        title: Task title (1-200 chars)
        description: Optional description (max 1000 chars)
        
    Returns:
        Created Task object with generated ID and timestamps
        
    Raises:
        ValueError: If title validation fails
    """
    global _next_id
    # Implementation here
    pass

def get_all_tasks() -> List[Task]:
    """
    Get all tasks in the system.
    
    Returns:
        List of all tasks, sorted by ID
    """
    # Implementation here
    pass

def get_task_by_id(task_id: int) -> Task | None:
    """
    Find a task by its ID.
    
    Args:
        task_id: The unique ID of the task to find
        
    Returns:
        Task object if found, None otherwise
    """
    # Implementation here
    pass

def update_task(task_id: int, title: str | None = None, description: str | None = None) -> Task | None:
    """
    Update task fields.
    
    Args:
        task_id: The ID of the task to update
        title: New title (optional, None to skip)
        description: New description (optional, None to skip)
        
    Returns:
        Updated Task object if successful, None if task not found
        
    Raises:
        ValueError: If title validation fails
    """
    # Implementation here
    pass

def delete_task(task_id: int) -> bool:
    """
    Delete a task by ID.
    
    Args:
        task_id: The ID of the task to delete
        
    Returns:
        True if task was deleted, False if task not found
    """
    # Implementation here
    pass

def toggle_task_status(task_id: int) -> Task | None:
    """
    Toggle the completion status of a task.
    
    Args:
        task_id: The ID of the task to toggle
        
    Returns:
        Updated Task object if successful, None if task not found
    """
    # Implementation here
    pass
```

### utils.py
```python
from typing import Optional
from models import Task

def validate_title(title: str) -> str:
    """
    Validate and process a task title.
    
    Args:
        title: The title to validate
        
    Returns:
        Processed title (trimmed)
        
    Raises:
        ValueError: If title is invalid
    """
    # Implementation here
    pass

def validate_description(desc: str | None) -> str | None:
    """
    Validate and process a task description.
    
    Args:
        desc: The description to validate (may be None)
        
    Returns:
        Processed description (trimmed) or None
        
    Raises:
        ValueError: If description is too long
    """
    # Implementation here
    pass

def format_task_display(task: Task) -> str:
    """
    Format a task for display in the UI.
    
    Args:
        task: The task to format
        
    Returns:
        Formatted string with task information
    """
    # Implementation here
    pass

def get_status_icon(completed: bool) -> str:
    """
    Get the appropriate status icon.
    
    Args:
        completed: Whether the task is completed
        
    Returns:
        ✓ for completed tasks, ⬜ for pending
    """
    # Implementation here
    pass

def confirm_action(prompt: str) -> bool:
    """
    Prompt user for confirmation.
    
    Args:
        prompt: The confirmation message to display
        
    Returns:
        True if user confirms (types 'y'), False otherwise
    """
    # Implementation here
    pass
```

### main.py
```python
def display_menu():
    """
    Display the main menu options to the user.
    """
    # Implementation here
    pass

def get_user_choice() -> str:
    """
    Get and validate the user's menu selection.
    
    Returns:
        The user's choice as a string
    """
    # Implementation here
    pass

def handle_add_task():
    """
    Handle the add task workflow.
    """
    # Implementation here
    pass

def handle_view_tasks():
    """
    Handle the view tasks workflow.
    """
    # Implementation here
    pass

def handle_update_task():
    """
    Handle the update task workflow.
    """
    # Implementation here
    pass

def handle_delete_task():
    """
    Handle the delete task workflow.
    """
    # Implementation here
    pass

def handle_mark_complete():
    """
    Handle the mark task complete workflow.
    """
    # Implementation here
    pass

def main():
    """
    Main application entry point.
    """
    # Implementation here
    pass
```

## Performance Considerations
- In-memory storage with O(n) lookup for get_task_by_id
- For Phase I, this is acceptable given the limited scope
- In future phases with persistent storage, indexing would be needed

## Security Considerations
- Input validation is critical to prevent data corruption
- No external dependencies reduces attack vectors
- Console application has minimal network exposure

## Testing Strategy
- Manual testing of all features per constitution
- Test valid and invalid inputs per constitution
- Test edge cases per constitution
- Unit tests for individual functions
- Integration tests for end-to-end flows