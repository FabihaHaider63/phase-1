"""
Formatting utilities for CLI output.
"""
import json
from typing import Any, Dict, List
from ..models.task import Task


def format_task_as_dict(task: Task) -> Dict[str, Any]:
    """
    Format a task as a dictionary for JSON output.
    """
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": task.created_at.isoformat() if task.created_at else None
    }


def format_tasks_list(tasks: List[Task]) -> List[Dict[str, Any]]:
    """
    Format a list of tasks as dictionaries for JSON output.
    """
    return [format_task_as_dict(task) for task in tasks]


def format_response(data: Any) -> str:
    """
    Format a response as JSON string.
    """
    return json.dumps(data, indent=2)


def format_task_output(task: Task, simple_format: bool = False) -> str:
    """
    Format a single task for display.
    """
    if simple_format:
        status = "✓" if task.completed else "○"
        desc = f" - {task.description}" if task.description else ""
        return f"[{status}] {task.id}: {task.title}{desc}"
    else:
        return format_response(format_task_as_dict(task))