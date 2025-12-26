# Todo Console App

A simple command-line todo application that stores tasks in memory. This application allows users to manage their tasks through a CLI interface with the following functionality:
- Add new tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete

## Features

1. **Add Task**
   - Input: title (string), description (string, optional)
   - Action: store task in memory with unique ID
   - Output: confirmation message

2. **View Task List**
   - Action: list all tasks in memory
   - Output: ID, title, description, completion status

3. **Update Task**
   - Input: task ID, new title (optional), new description (optional)
   - Action: update task fields in memory
   - Output: confirmation message
   - Constraints: task ID must exist

4. **Delete Task**
   - Input: task ID
   - Action: remove task from memory
   - Output: confirmation message
   - Constraints: task ID must exist

5. **Mark Complete / Incomplete**
   - Input: task ID
   - Action: toggle task completion status
   - Output: updated status message
   - Constraints: task ID must exist

## Prerequisites

- Python 3.13+

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo-console-app
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the package in development mode:
   ```bash
   pip install -e .
   ```

## Usage

### Add a Task
```bash
todo-app add "Task Title" "Optional task description"
```

### View All Tasks
```bash
todo-app list
```

### Update a Task
```bash
todo-app update 1 --title "New Title" --description "New description"
```

### Delete a Task
```bash
todo-app delete 1
```

### Mark Task Complete/Incomplete
```bash
todo-app complete 1    # Mark as complete
todo-app incomplete 1  # Mark as incomplete
```

## Development

For development, install dependencies in editable mode:
```bash
pip install -e .
```

Run the application in development mode:
```bash
python -m src.main
```

## Architecture

The application follows clean architecture principles with separation of concerns:

- `src/models/` - Contains data models (Task) and storage manager
- `src/services/` - Contains business logic (TaskService)
- `src/cli/` - Contains command handlers and formatters
- `src/exceptions.py` - Contains custom exceptions
- `src/main.py` - Entry point with CLI argument parsing

## Testing

To run tests:
```bash
pytest
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

MIT License