"""
Custom exceptions for the Todo Console App.
"""


class TaskNotFoundError(Exception):
    """Raised when a task with a given ID is not found."""
    pass


class DuplicateTaskTitleError(Exception):
    """Raised when attempting to create a task with a title that already exists."""
    pass


class InvalidTaskError(Exception):
    """Raised when a task does not meet validation requirements."""
    pass


class EmptyTitleError(Exception):
    """Raised when a task title is empty or contains only whitespace."""
    pass