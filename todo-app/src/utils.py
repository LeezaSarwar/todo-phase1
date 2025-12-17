"""
Utility functions for the Todo Console App.

This module contains validation and formatting functions
used throughout the application.

Based on specification: @specs/features/task-crud.md
"""

from typing import Optional
from models import Task


def validate_title(title: str) -> str:
    """
    Validate and process a task title.
    
    Based on specification: @specs/features/task-crud.md
    Validation Rules section for Title
    
    Args:
        title: The title to validate
        
    Returns:
        Processed title (trimmed)
        
    Raises:
        ValueError: If title is invalid
    """
    # Trim whitespace
    processed_title = title.strip()
    
    # Check if title is empty
    if not processed_title:
        raise ValueError("Error: Title cannot be empty")
    
    # Check length (1-200 characters)
    if len(processed_title) < 1 or len(processed_title) > 200:
        raise ValueError("Error: Title must be 1-200 characters")
    
    return processed_title


def validate_description(desc: str | None) -> str | None:
    """
    Validate and process a task description.
    
    Based on specification: @specs/features/task-crud.md
    Validation Rules section for Description
    
    Args:
        desc: The description to validate (may be None)
        
    Returns:
        Processed description (trimmed) or None
        
    Raises:
        ValueError: If description is too long
    """
    if desc is None:
        return None
    
    # Trim whitespace
    processed_desc = desc.strip()
    
    # Check length (max 1000 characters)
    if len(processed_desc) > 1000:
        raise ValueError("Error: Description cannot exceed 1000 characters")
    
    return processed_desc if processed_desc else None


def format_task_display(task: Task) -> str:
    """
    Format a task for display in the UI.
    
    Based on specification: @specs/features/task-crud.md
    View Tasks Criteria section
    
    Args:
        task: The task to format
        
    Returns:
        Formatted string with task information
    """
    # Use the to_display_string method from the Task model
    return task.to_display_string()


def get_status_icon(completed: bool) -> str:
    """
    Get the appropriate status icon.
    
    Based on specification: @specs/features/task-crud.md
    View Tasks Criteria section
    
    Args:
        completed: Whether the task is completed
        
    Returns:
        ✓ for completed tasks, ⬜ for pending
    """
    return "✓" if completed else "⬜"


def confirm_action(prompt: str) -> bool:
    """
    Prompt user for confirmation.
    
    Based on specification: @specs/features/task-crud.md
    Delete Task Criteria section
    
    Args:
        prompt: The confirmation message to display
        
    Returns:
        True if user confirms (types 'y'), False otherwise
    """
    response = input(f"{prompt} (y/n): ").strip().lower()
    return response == 'y'