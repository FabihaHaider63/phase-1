import argparse
import sys
from typing import List
from .services.task_service import TaskService
from .models.storage import InMemoryTaskStorage
from .cli.commands import (
    handle_add_command,
    handle_list_command,
    handle_update_command,
    handle_delete_command,
    handle_complete_command,
    handle_incomplete_command
)
from .cli.formatters import format_response, format_task_output


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        description="Todo Console App - A simple in-memory todo application"
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Title of the task')
    add_parser.add_argument('description', nargs='?', default=None,
                           help='Description of the task (optional)')
    add_parser.add_argument('--completed', action='store_true',
                           help='Mark the task as completed initially')

    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('--completed', type=bool,
                           help='Filter by completion status')
    list_parser.add_argument('--sort', choices=['id', 'title', 'created_at'],
                           help='Sort by field (id, title, created_at)')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('id', type=int, help='ID of the task to update')
    update_parser.add_argument('--title', help='New title for the task')
    update_parser.add_argument('--description', help='New description for the task')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('id', type=int, help='ID of the task to delete')
    delete_parser.add_argument('--force', action='store_true',
                              help='Skip confirmation prompt')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark a task as complete')
    complete_parser.add_argument('id', type=int, help='ID of the task to mark complete')

    # Incomplete command
    incomplete_parser = subparsers.add_parser('incomplete', help='Mark a task as incomplete')
    incomplete_parser.add_argument('id', type=int, help='ID of the task to mark incomplete')

    return parser


def main(args_list: List[str] = None) -> int:
    """Main entry point for the CLI application."""
    if args_list is None:
        args_list = sys.argv[1:]

    parser = create_parser()
    args = parser.parse_args(args_list)

    # Initialize the storage and service
    storage = InMemoryTaskStorage()
    service = TaskService(storage)

    # Handle commands
    if args.command == 'add':
        response = handle_add_command(service, args.title, args.description, args.completed)
        print(format_response(response))
        return 0 if response['status'] == 'success' else 1

    elif args.command == 'list':
        response = handle_list_command(service, args.completed, args.sort)
        if response['status'] == 'success':
            # Format and print tasks in a user-friendly way
            if response['tasks']:
                for task_data in response['tasks']:
                    # Create a temporary task object for formatting
                    from .models.task import Task
                    from datetime import datetime
                    temp_task = Task(
                        id=task_data['id'],
                        title=task_data['title'],
                        description=task_data['description'],
                        completed=task_data['completed'],
                        created_at=datetime.fromisoformat(task_data['created_at']) if task_data['created_at'] else None
                    )
                    print(format_task_output(temp_task, simple_format=True))
            else:
                print("No tasks found.")
        else:
            print(format_response(response))
        return 0 if response['status'] == 'success' else 1

    elif args.command == 'update':
        response = handle_update_command(service, args.id, args.title, args.description)
        print(format_response(response))
        return 0 if response['status'] == 'success' else 1

    elif args.command == 'delete':
        # Handle delete with confirmation if needed
        response = handle_delete_command(service, args.id, args.force)

        # If we get a warning about confirmation needed, ask user
        if response.get('status') == 'warning':
            print(response['message'])
            user_response = input(f"Are you sure you want to delete the completed task? (y/N): ")
            if user_response.lower() in ['y', 'yes']:
                # Force the deletion
                response = handle_delete_command(service, args.id, force=True)
            else:
                print("Deletion cancelled.")
                return 0

        print(format_response(response))
        return 0 if response.get('status') == 'success' else 1

    elif args.command == 'complete':
        response = handle_complete_command(service, args.id)
        print(format_response(response))
        return 0 if response['status'] == 'success' else 1

    elif args.command == 'incomplete':
        response = handle_incomplete_command(service, args.id)
        print(format_response(response))
        return 0 if response['status'] == 'success' else 1

    else:
        # No command provided, show help
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())