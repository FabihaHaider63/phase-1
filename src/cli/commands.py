"""
Command handlers for the CLI interface.
This module contains the logic for handling each command.
"""
from typing import Optional
from ..services.task_service import TaskService
from ..models.task import Task


def handle_add_command(service: TaskService, title: str, description: Optional[str] = None,
                     completed: bool = False) -> dict:
    """
    Handle the add command.
    """
    try:
        task = service.add_task(title, description, completed)
        return {
            "status": "success",
            "task_id": task.id,
            "message": f"Task '{task.title}' added successfully"
        }
    except ValueError as e:
        return {
            "status": "error",
            "error_code": "INVALID_INPUT",
            "message": str(e)
        }
    except Exception as e:
        return {
            "status": "error",
            "error_code": "DUPLICATE_TITLE",
            "message": str(e)
        }


def handle_list_command(service: TaskService, completed: Optional[bool] = None,
                      sort_by: Optional[str] = None) -> dict:
    """
    Handle the list command.
    """
    try:
        tasks = service.get_all_tasks()

        # Apply filters if provided
        if completed is not None:
            tasks = [task for task in tasks if task.completed == completed]

        # Apply sorting if provided
        if sort_by == 'id':
            tasks.sort(key=lambda t: t.id)
        elif sort_by == 'title':
            tasks.sort(key=lambda t: t.title)
        elif sort_by == 'created_at':
            tasks.sort(key=lambda t: t.created_at)

        # Format tasks for output
        formatted_tasks = []
        for task in tasks:
            formatted_task = {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "created_at": task.created_at.isoformat() if task.created_at else None
            }
            formatted_tasks.append(formatted_task)

        return {
            "status": "success",
            "tasks": formatted_tasks
        }
    except Exception as e:
        return {
            "status": "error",
            "error_code": "LIST_ERROR",
            "message": str(e)
        }


def handle_update_command(service: TaskService, task_id: int, title: Optional[str] = None,
                        description: Optional[str] = None) -> dict:
    """
    Handle the update command.
    """
    try:
        # Validate that at least one field is being updated
        if title is None and description is None:
            return {
                "status": "error",
                "error_code": "INVALID_INPUT",
                "message": "At least one field (title or description) must be provided for update"
            }

        success = service.update_task(task_id, title, description)
        if success:
            return {
                "status": "success",
                "message": f"Task {task_id} updated successfully"
            }
        else:
            return {
                "status": "error",
                "error_code": "TASK_NOT_FOUND",
                "message": f"Task with ID {task_id} not found"
            }
    except ValueError as e:
        return {
            "status": "error",
            "error_code": "INVALID_INPUT",
            "message": str(e)
        }


def handle_delete_command(service: TaskService, task_id: int, force: bool = False) -> dict:
    """
    Handle the delete command.
    """
    try:
        # Check if task exists
        task = service.get_task_by_id(task_id)
        if task is None:
            return {
                "status": "error",
                "error_code": "TASK_NOT_FOUND",
                "message": f"Task with ID {task_id} not found"
            }

        # Confirm deletion if task is completed and --force is not used
        if task.completed and not force:
            return {
                "status": "warning",
                "message": f"Task '{task.title}' is completed. Use --force to delete without confirmation."
            }

        success = service.delete_task(task_id)
        if success:
            return {
                "status": "success",
                "message": f"Task {task_id} deleted successfully"
            }
        else:
            return {
                "status": "error",
                "error_code": "TASK_NOT_FOUND",
                "message": f"Task with ID {task_id} not found"
            }
    except Exception as e:
        return {
            "status": "error",
            "error_code": "DELETE_ERROR",
            "message": str(e)
        }


def handle_complete_command(service: TaskService, task_id: int) -> dict:
    """
    Handle the complete command.
    """
    try:
        task = service.get_task_by_id(task_id)
        if task is None:
            return {
                "status": "error",
                "error_code": "TASK_NOT_FOUND",
                "message": f"Task with ID {task_id} not found"
            }

        success = service.toggle_task_status(task_id)
        if success:
            return {
                "status": "success",
                "task_id": task_id,
                "completed": task.completed,  # This will be the new status after toggle
                "message": f"Task {task_id} marked as {'complete' if task.completed else 'incomplete'}"
            }
        else:
            return {
                "status": "error",
                "error_code": "TOGGLE_ERROR",
                "message": f"Failed to toggle status for task {task_id}"
            }
    except Exception as e:
        return {
            "status": "error",
            "error_code": "COMPLETE_ERROR",
            "message": str(e)
        }


def handle_incomplete_command(service: TaskService, task_id: int) -> dict:
    """
    Handle the incomplete command.
    """
    try:
        task = service.get_task_by_id(task_id)
        if task is None:
            return {
                "status": "error",
                "error_code": "TASK_NOT_FOUND",
                "message": f"Task with ID {task_id} not found"
            }

        # Since toggle_task_status works for both complete and incomplete,
        # we need to check the current status and only toggle if it's currently complete
        if not task.completed:
            return {
                "status": "success",
                "task_id": task_id,
                "completed": False,
                "message": f"Task {task_id} is already incomplete"
            }

        success = service.toggle_task_status(task_id)
        if success:
            return {
                "status": "success",
                "task_id": task_id,
                "completed": task.completed,  # This will be the new status after toggle
                "message": f"Task {task_id} marked as {'complete' if task.completed else 'incomplete'}"
            }
        else:
            return {
                "status": "error",
                "error_code": "TOGGLE_ERROR",
                "message": f"Failed to toggle status for task {task_id}"
            }
    except Exception as e:
        return {
            "status": "error",
            "error_code": "INCOMPLETE_ERROR",
            "message": str(e)
        }