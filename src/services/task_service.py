from typing import List, Optional, Dict, Any
from ..models.task import Task
from ..models.storage import InMemoryTaskStorage


class TaskService:
    """
    Service layer for task operations following clean architecture principles.
    """
    def __init__(self, storage: InMemoryTaskStorage):
        self.storage = storage

    def add_task(self, title: str, description: Optional[str] = None,
                 completed: bool = False) -> Task:
        """
        Adds a new task with the given title and optional description.
        Ensures the title is unique across all tasks.
        """
        # Check for duplicate title
        all_tasks = self.storage.get_all_tasks()
        for task in all_tasks:
            if task.title == title:
                raise ValueError(f"Task with title '{title}' already exists")

        # Create a new task with the next available ID
        task_id = self.storage.get_next_id()
        task = Task(id=task_id, title=title, description=description, completed=completed)

        # Validate the task before adding
        task.validate()

        self.storage.add_task(task)
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.
        """
        return self.storage.get_task_by_id(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieves all tasks.
        """
        return self.storage.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None) -> bool:
        """
        Updates an existing task's title or description.
        Ensures the title remains unique and is not empty.
        """
        task = self.storage.get_task_by_id(task_id)
        if task is None:
            return False

        # If a new title is provided, check for uniqueness
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty or contain only whitespace")

            # Check for duplicate title (excluding the current task)
            all_tasks = self.storage.get_all_tasks()
            for existing_task in all_tasks:
                if existing_task.id != task_id and existing_task.title == title:
                    raise ValueError(f"Task with title '{title}' already exists")

        # Prepare updates
        updates = {}
        if title is not None:
            updates['title'] = title
        if description is not None:
            updates['description'] = description

        # Perform the update
        return self.storage.update_task(task_id, updates)

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by its ID.
        """
        return self.storage.delete_task(task_id)

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggles the completion status of a task.
        """
        return self.storage.toggle_task_status(task_id)