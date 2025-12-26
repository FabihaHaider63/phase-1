from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with ID (integer), title (string), 
    description (string, optional), and completion status (boolean)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the created_at field if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def validate(self) -> bool:
        """
        Validates the task according to the rules:
        - title must not be empty or contain only whitespace
        - id must be a positive integer
        - completed must be a boolean value
        """
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")
        
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        if not isinstance(self.completed, bool):
            raise ValueError("Task completion status must be a boolean")
        
        return True