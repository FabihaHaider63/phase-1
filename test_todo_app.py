#!/usr/bin/env python3
"""
Test script for the Todo Console App to verify all functionality works correctly.
This script tests all required functionality within a single session where the in-memory storage persists.
"""

from src.models.storage import InMemoryTaskStorage
from src.services.task_service import TaskService
from src.cli.commands import (
    handle_add_command,
    handle_list_command,
    handle_update_command,
    handle_delete_command,
    handle_complete_command,
    handle_incomplete_command
)
from src.cli.formatters import format_response

def run_tests():
    print("=== Starting Todo Console App Tests ===\n")
    
    # Initialize storage and service (this keeps data in memory for the duration of the test)
    storage = InMemoryTaskStorage()
    service = TaskService(storage)
    
    # Test 1: Add 2 tasks
    print("1. ADDING TASKS:")
    print("Command: add 'Task 1' 'This is the first task'")
    response1 = handle_add_command(service, "Task 1", "This is the first task")
    print("Output:", format_response(response1))
    print("Expected: Task added successfully with status 'success'\n")
    
    print("Command: add 'Task 2' 'This is the second task'")
    response2 = handle_add_command(service, "Task 2", "This is the second task")
    print("Output:", format_response(response2))
    print("Expected: Task added successfully with status 'success'\n")
    
    # Test 2: List all tasks
    print("2. LISTING ALL TASKS:")
    print("Command: list")
    response_list = handle_list_command(service)
    print("Output:", format_response(response_list))
    print("Expected: Both tasks listed with status 'success'\n")
    
    # Test 3: Update a task by ID
    print("3. UPDATING A TASK:")
    print("Command: update 1 --title 'Updated Task 1' --description 'Updated description'")
    response_update = handle_update_command(service, 1, "Updated Task 1", "Updated description")
    print("Output:", format_response(response_update))
    print("Expected: Task updated successfully with status 'success'\n")
    
    # Test 4: Mark a task as complete
    print("4. MARKING TASK AS COMPLETE:")
    print("Command: complete 1")
    response_complete = handle_complete_command(service, 1)
    print("Output:", format_response(response_complete))
    print("Expected: Task marked as complete with status 'success'\n")
    
    # Test 5: Mark it as incomplete
    print("5. MARKING TASK AS INCOMPLETE:")
    print("Command: incomplete 1")
    response_incomplete = handle_incomplete_command(service, 1)
    print("Output:", format_response(response_incomplete))
    print("Expected: Task marked as incomplete with status 'success'\n")
    
    # Test 6: Delete a task
    print("6. DELETING A TASK:")
    print("Command: delete 1")
    response_delete = handle_delete_command(service, 1)
    print("Output:", format_response(response_delete))
    print("Expected: Task deleted successfully with status 'success'\n")
    
    # Test 7: Try an invalid ID and verify error handling
    print("7. TRYING INVALID ID:")
    print("Command: update 999 --title 'Non-existent task'")
    response_invalid = handle_update_command(service, 999, "Non-existent task", "This shouldn't work")
    print("Output:", format_response(response_invalid))
    print("Expected: Error message with status 'error' and TASK_NOT_FOUND code\n")
    
    print("=== Tests completed ===")

if __name__ == "__main__":
    run_tests()