"""
Data models for the Todo Console App.

This module defines the Task dataclass which represents a single task
in the todo application.

Based on specification: @specs/features/task-crud.md
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo app.
    
    Based on specification: @specs/features/task-crud.md
    Task Data Model section
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Initialize datetime fields if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()
    
    def to_display_string(self) -> str:
        """
        Format the task for display purposes.
        
        Returns:
            Formatted string representation of the task
        """
        # Format the creation timestamp
        created_str = self.created_at.strftime("%Y-%m-%d %H:%M")
        
        # Get status icon based on completion status
        status_icon = "✓" if self.completed else "⬜"
        
        # Format the display string
        display_str = f"[{self.id}] {status_icon} {self.title} (Created: {created_str})"
        
        # Add description if it exists
        if self.description:
            display_str += f"\n    Description: {self.description}"
        
        return display_str