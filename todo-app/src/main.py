"""
Main application module for the Todo Console App.

This module contains the user interface and main application loop
for interacting with tasks.

Based on specification: @specs/features/task-crud.md
"""

from typing import Optional
from task_manager import (
    create_task, get_all_tasks, get_task_by_id,
    update_task, delete_task, toggle_task_status
)
from utils import confirm_action


def display_menu():
    """
    Display the main menu options to the user.
    
    Based on specification: @specs/features/task-crud.md
    UI Standards section
    """
    print("\n" + "="*40)
    print("TODO CONSOLE APP")
    print("="*40)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Exit")
    print("-"*40)


def get_user_choice() -> str:
    """
    Get and validate the user's menu selection.

    Based on specification: @specs/features/task-crud.md
    Error Handling section

    Returns:
        The user's choice as a string
    """
    try:
        choice = input("Select an option (1-6): ").strip()
        if choice in ['1', '2', '3', '4', '5', '6']:
            return choice
        else:
            print("Error: Invalid menu choice. Please select 1-6.")
            return get_user_choice()  # Recursive call to retry
    except KeyboardInterrupt:
        print("\nExiting application...")
        return '6'  # Return exit option
    except EOFError:
        print("\nExiting application...")
        return '6'  # Return exit option


def handle_add_task():
    """
    Handle the add task workflow.
    
    Based on specification: @specs/features/task-crud.md
    Add Task Criteria section
    """
    try:
        print("\n--- Add New Task ---")
        
        # Get title with validation
        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Title cannot be empty")
            return
        
        # Get optional description
        description_input = input("Enter task description (optional, press Enter to skip): ").strip()
        description = description_input if description_input else None
        
        # Create the task
        task = create_task(title, description)
        
        # Show success message
        print(f"✓ Task added successfully! [ID: {task.id}]")
        
    except ValueError as e:
        print(e)
    except Exception as e:
        print(f"Error: {str(e)}")


def handle_view_tasks():
    """
    Handle the view tasks workflow.
    
    Based on specification: @specs/features/task-crud.md
    View Tasks Criteria section
    """
    tasks = get_all_tasks()
    
    if not tasks:
        print("\nNo tasks yet. Add one to get started!")
        return
    
    print("\n--- All Tasks ---")
    for task in tasks:
        # Format and display each task
        status_icon = "✓" if task.completed else "⬜"
        created_str = task.created_at.strftime("%Y-%m-%d %H:%M")
        print(f"[{task.id}] {status_icon} {task.title} (Created: {created_str})")
        
        # Show description if present
        if task.description:
            print(f"    Description: {task.description}")


def handle_update_task():
    """
    Handle the update task workflow.
    
    Based on specification: @specs/features/task-crud.md
    Update Task Criteria section
    """
    try:
        print("\n--- Update Task ---")
        
        # Get task ID
        id_input = input("Enter task ID to update: ").strip()
        if not id_input.isdigit():
            print("Error: Task ID must be a positive integer")
            return
            
        task_id = int(id_input)
        
        # Check if task exists
        task = get_task_by_id(task_id)
        if not task:
            print(f"Error: Task {task_id} not found")
            return
        
        print(f"Current task: {task.title}")
        
        # Get new title (or skip)
        new_title_input = input(f"Enter new title (current: '{task.title}', press Enter to skip): ").strip()
        new_title = new_title_input if new_title_input else None
        
        # Get new description (or skip)
        new_desc_input = input(f"Enter new description (current: '{task.description or 'None'}', press Enter to skip): ").strip()
        new_description = new_desc_input if new_desc_input else None
        
        # Update the task
        updated_task = update_task(task_id, new_title, new_description)
        
        if updated_task:
            print(f"✓ Task {task_id} updated successfully!")
        else:
            print("No changes made to the task.")
        
    except ValueError as e:
        print(e)
    except Exception as e:
        print(f"Error: {str(e)}")


def handle_delete_task():
    """
    Handle the delete task workflow.
    
    Based on specification: @specs/features/task-crud.md
    Delete Task Criteria section
    """
    try:
        print("\n--- Delete Task ---")
        
        # Get task ID
        id_input = input("Enter task ID to delete: ").strip()
        if not id_input.isdigit():
            print("Error: Task ID must be a positive integer")
            return
            
        task_id = int(id_input)
        
        # Check if task exists
        task = get_task_by_id(task_id)
        if not task:
            print(f"Error: Task {task_id} not found")
            return
        
        # Confirm deletion
        if confirm_action(f"Delete '{task.title}'?"):
            # Delete the task
            success = delete_task(task_id)
            
            if success:
                print(f"✓ Task {task_id} deleted successfully!")
            else:
                print(f"Error: Could not delete task {task_id}")
        else:
            print("Deletion cancelled.")
        
    except ValueError as e:
        print(e)
    except Exception as e:
        print(f"Error: {str(e)}")


def handle_mark_complete():
    """
    Handle the mark task complete workflow.
    
    Based on specification: @specs/features/task-crud.md
    Mark Complete Criteria section
    """
    try:
        print("\n--- Mark Task Complete ---")
        
        # Get task ID
        id_input = input("Enter task ID to toggle status: ").strip()
        if not id_input.isdigit():
            print("Error: Task ID must be a positive integer")
            return
            
        task_id = int(id_input)
        
        # Check if task exists
        task = get_task_by_id(task_id)
        if not task:
            print(f"Error: Task {task_id} not found")
            return
        
        # Toggle status
        updated_task = toggle_task_status(task_id)
        
        if updated_task:
            status_str = "completed" if updated_task.completed else "pending"
            print(f"✓ Task {task_id} marked as {status_str}!")
        else:
            print(f"Error: Could not update task {task_id}")
        
    except ValueError as e:
        print(e)
    except Exception as e:
        print(f"Error: {str(e)}")


def main():
    """
    Main application entry point.
    
    Based on specification: @specs/features/task-crud.md
    """
    print("Welcome to the Todo Console App!")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == '1':
            handle_add_task()
        elif choice == '2':
            handle_view_tasks()
        elif choice == '3':
            handle_update_task()
        elif choice == '4':
            handle_delete_task()
        elif choice == '5':
            handle_mark_complete()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Error: Invalid menu choice. Please select 1-6.")
        
        # Pause to allow user to see results before showing menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()