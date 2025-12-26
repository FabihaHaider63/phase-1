# Quickstart Guide: Todo Console App

## Prerequisites

- Python 3.13+ installed
- UV package manager (for dependency management if needed in future)

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

## Running the Application

Execute the main application file:
```bash
python -m src.main
```

Or if there's a console script entry point:
```bash
todo-app
```

## Basic Usage

### Add a Task
```bash
python -m src.main add "Task Title" "Optional task description"
```

### View All Tasks
```bash
python -m src.main list
```

### Update a Task
```bash
python -m src.main update 1 "New Title" "New description"
```

### Delete a Task
```bash
python -m src.main delete 1
```

### Mark Task Complete/Incomplete
```bash
python -m src.main complete 1    # Mark as complete
python -m src.main incomplete 1  # Mark as incomplete
```

## Running Tests

Execute the test suite:
```bash
pytest
```

Or with coverage:
```bash
pytest --cov=src
```

## Development

For development, install dependencies in editable mode:
```bash
uv install --editable .
```

Run in development mode:
```bash
python -m src.main --dev
```