from typing import List, Optional
from .task import Task


class InMemoryTaskStorage:
    """
    Manages tasks in memory using a list data structure.
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, task: Task) -> None:
        """
        Appends a new task to the list and increments next_id if needed.
        """
        # Ensure the task has a valid ID
        if task.id == 0:
            task.id = self._next_id
            self._next_id += 1
        elif task.id >= self._next_id:
            # If a task is added with a higher ID, update the next_id
            self._next_id = task.id + 1
        
        self._tasks.append(task)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Finds and returns the task with the given ID.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks in the order they were added.
        """
        return self._tasks.copy()

    def update_task(self, task_id: int, updates: dict) -> bool:
        """
        Updates fields of the task with the given ID.
        Returns True if the task was found and updated, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Apply updates
        for field, value in updates.items():
            if hasattr(task, field):
                setattr(task, field, value)
        
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Removes the task with the given ID from the list.
        Returns True if the task was found and deleted, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        self._tasks.remove(task)
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggles the completed status of the task with the given ID.
        Returns True if the task was found and status toggled, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        task.completed = not task.completed
        return True

    def get_next_id(self) -> int:
        """
        Returns the next available ID.
        """
        return self._next_id