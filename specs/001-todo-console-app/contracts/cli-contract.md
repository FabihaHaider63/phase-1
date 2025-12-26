# API Contract: Todo Console App

## CLI Interface Definition

### Command: `add`
**Description**: Add a new task to the list
**Arguments**:
- `title` (required, string): Title of the task
- `description` (optional, string): Description of the task
**Options**:
- `--completed` (optional, boolean): Whether the task is initially completed
**Output**: JSON object with task ID and confirmation message
```json
{
  "status": "success",
  "task_id": 1,
  "message": "Task 'Task Title' added successfully"
}
```

### Command: `list`
**Description**: List all tasks
**Arguments**: None
**Options**:
- `--completed` (optional, boolean): Filter by completion status
- `--sort` (optional, string): Sort by field (id, title, created_at)
**Output**: JSON array of task objects
```json
[
  {
    "id": 1,
    "title": "Task Title",
    "description": "Task description",
    "completed": false,
    "created_at": "2025-12-25T10:30:00Z"
  }
]
```

### Command: `update`
**Description**: Update an existing task
**Arguments**:
- `id` (required, int): ID of the task to update
- `title` (optional, string): New title for the task
- `description` (optional, string): New description for the task
**Output**: JSON object with confirmation message
```json
{
  "status": "success",
  "message": "Task 1 updated successfully"
}
```

### Command: `delete`
**Description**: Delete a task
**Arguments**:
- `id` (required, int): ID of the task to delete
**Options**:
- `--force` (optional, boolean): Skip confirmation prompt
**Output**: JSON object with confirmation message
```json
{
  "status": "success",
  "message": "Task 1 deleted successfully"
}
```

### Command: `complete`
**Description**: Mark a task as complete
**Arguments**:
- `id` (required, int): ID of the task to mark complete
**Output**: JSON object with updated status
```json
{
  "status": "success",
  "task_id": 1,
  "completed": true,
  "message": "Task 1 marked as complete"
}
```

### Command: `incomplete`
**Description**: Mark a task as incomplete
**Arguments**:
- `id` (required, int): ID of the task to mark incomplete
**Output**: JSON object with updated status
```json
{
  "status": "success",
  "task_id": 1,
  "completed": false,
  "message": "Task 1 marked as incomplete"
}
```

## Error Handling

### Common Error Responses
```json
{
  "status": "error",
  "error_code": "TASK_NOT_FOUND",
  "message": "Task with ID 1 does not exist"
}
```

### Error Codes
- `TASK_NOT_FOUND`: Requested task ID does not exist
- `DUPLICATE_TITLE`: Task title already exists
- `INVALID_INPUT`: Provided input does not meet validation requirements
- `EMPTY_TITLE`: Task title is empty or contains only whitespace