# Data Model - Todo Console App

## Entity: Task

### Fields
- **id** (int): Auto-incremented unique identifier
  - Type: int
  - Constraints: Positive integer, auto-generated
  - Required: Yes

- **title** (str): Task title
  - Type: str
  - Constraints: 1-200 characters, non-empty, trimmed of whitespace
  - Required: Yes
  - Validation: Must pass validate_title() function

- **description** (str | None): Optional task description
  - Type: str | None
  - Constraints: Max 1000 characters, can be None
  - Required: No (optional field)
  - Validation: Must pass validate_description() function or be None

- **completed** (bool): Status indicator
  - Type: bool
  - Default: False
  - Required: Yes (defaults to False)

- **created_at** (datetime): Timestamp of task creation
  - Type: datetime
  - Default: Current timestamp when task is created
  - Required: Yes (automatically set)

- **updated_at** (datetime | None): Timestamp of last modification
  - Type: datetime | None
  - Default: None
  - Required: No (set when task is updated)

### State Transitions
- **Incomplete → Complete**: When user toggles task status using mark complete functionality
- **Complete → Incomplete**: When user toggles task status again
- **New → Incomplete**: When task is first created, completed status is set to False

### Relationships
- No direct relationships to other entities in Phase I
- All tasks stored in a single in-memory list

### Validation Rules
- Title: 1-200 characters, required field
- Description: Optional, max 1000 characters
- ID: Must be positive integer, auto-incremented
- Completed: Boolean value only
- created_at: Must be a valid datetime object
- updated_at: Must be a valid datetime object or None

### Example Instance
```python
Task(
    id=1,
    title="Complete project proposal",
    description="Write and review the project proposal document",
    completed=False,
    created_at=datetime(2025, 12, 16, 10, 30, 0),
    updated_at=None
)
```