# Data Model: Todo Console App

## Task Entity

### Fields
- `id` (int): Unique identifier for the task, assigned sequentially starting from 1
- `title` (str): Title of the task, must be unique across all tasks
- `description` (str, optional): Detailed description of the task, can be empty
- `completed` (bool): Status indicating whether the task is completed (default: False)
- `created_at` (datetime): Timestamp when the task was created

### Relationships
- None (standalone entity)

### Validation Rules
- `title` must not be empty or contain only whitespace
- `title` must be unique across all tasks in memory
- `id` must be a positive integer
- `completed` must be a boolean value

### State Transitions
- `completed` can transition from `False` to `True` (mark complete)
- `completed` can transition from `True` to `False` (mark incomplete)

## In-Memory Storage

### Data Structure
- `tasks` (list): A list containing Task objects in the order they were added
- `next_id` (int): Counter for assigning the next available ID, starts at 1

### Operations
- `add_task(task)`: Appends a new task to the list and increments `next_id`
- `get_task_by_id(id)`: Finds and returns the task with the given ID
- `get_all_tasks()`: Returns all tasks in the order they were added
- `update_task(id, updates)`: Updates fields of the task with the given ID
- `delete_task(id)`: Removes the task with the given ID from the list
- `toggle_task_status(id)`: Toggles the completed status of the task with the given ID