"""
Task management functions for the Todo Console App.

This module contains all business logic for managing tasks,
including CRUD operations and status toggling.

Based on specification: @specs/features/task-crud.md
"""

from typing import List, Optional
from datetime import datetime
from models import Task
from utils import validate_title, validate_description


# In-memory storage for tasks
_tasks: List[Task] = []
_next_id: int = 1


def create_task(title: str, description: str | None = None) -> Task:
    """
    Create a new task.
    
    Based on specification: @specs/features/task-crud.md
    Add Task Criteria section
    
    Args:
        title: Task title (1-200 chars)
        description: Optional description (max 1000 chars)
        
    Returns:
        Created Task object with generated ID and timestamps
        
    Raises:
        ValueError: If title validation fails
    """
    global _next_id
    
    # Validate inputs
    validated_title = validate_title(title)
    validated_description = validate_description(description)
    
    # Create task with auto-generated ID and timestamps
    task = Task(
        id=_next_id,
        title=validated_title,
        description=validated_description,
        completed=False,  # Default to not completed
        created_at=datetime.now(),
        updated_at=None
    )
    
    # Add task to list
    _tasks.append(task)
    
    # Increment next ID for the next task
    _next_id += 1
    
    return task


def get_all_tasks() -> List[Task]:
    """
    Get all tasks in the system.
    
    Based on specification: @specs/features/task-crud.md
    View Tasks Criteria section
    
    Returns:
        List of all tasks, sorted by ID
    """
    return sorted(_tasks, key=lambda t: t.id)


def get_task_by_id(task_id: int) -> Task | None:
    """
    Find a task by its ID.
    
    Based on specification: @specs/features/task-crud.md
    Validation Rules section for Task ID
    
    Args:
        task_id: The unique ID of the task to find
        
    Returns:
        Task object if found, None otherwise
    """
    for task in _tasks:
        if task.id == task_id:
            return task
    return None


def update_task(task_id: int, title: str | None = None, description: str | None = None) -> Task | None:
    """
    Update task fields.
    
    Based on specification: @specs/features/task-crud.md
    Update Task Criteria section
    
    Args:
        task_id: The ID of the task to update
        title: New title (optional, None to skip)
        description: New description (optional, None to skip)
        
    Returns:
        Updated Task object if successful, None if task not found
        
    Raises:
        ValueError: If title validation fails
    """
    task = get_task_by_id(task_id)
    if not task:
        return None
    
    # Check if any updates are provided
    if title is None and description is None:
        # No changes to make
        return task
    
    # Validate title if provided
    if title is not None:
        validated_title = validate_title(title)
        task.title = validated_title
    
    # Validate description if provided
    if description is not None:
        validated_description = validate_description(description)
        task.description = validated_description
    
    # Update the updated_at timestamp
    task.updated_at = datetime.now()
    
    return task


def delete_task(task_id: int) -> bool:
    """
    Delete a task by ID.
    
    Based on specification: @specs/features/task-crud.md
    Delete Task Criteria section
    
    Args:
        task_id: The ID of the task to delete
        
    Returns:
        True if task was deleted, False if task not found
    """
    global _tasks
    
    task = get_task_by_id(task_id)
    if not task:
        return False
    
    # Remove the task from the list
    _tasks = [task for task in _tasks if task.id != task_id]
    return True


def toggle_task_status(task_id: int) -> Task | None:
    """
    Toggle the completion status of a task.
    
    Based on specification: @specs/features/task-crud.md
    Mark Complete Criteria section
    
    Args:
        task_id: The ID of the task to toggle
        
    Returns:
        Updated Task object if successful, None if task not found
    """
    task = get_task_by_id(task_id)
    if not task:
        return None
    
    # Toggle the completed status
    task.completed = not task.completed
    
    # Update the updated_at timestamp
    task.updated_at = datetime.now()
    
    return task