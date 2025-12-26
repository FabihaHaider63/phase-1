"""
Simple test to verify that the Todo Console App works as expected.
"""
import subprocess
import sys
import json


def test_add_task():
    """Test adding a task."""
    result = subprocess.run([sys.executable, "-m", "src.main", "add", "Test Task", "This is a test task"], 
                          capture_output=True, text=True)
    print("Add Task Output:")
    print(result.stdout)
    if result.stderr:
        print("Add Task Errors:")
        print(result.stderr)
    return result.returncode == 0


def test_list_tasks():
    """Test listing tasks."""
    result = subprocess.run([sys.executable, "-m", "src.main", "list"], 
                          capture_output=True, text=True)
    print("List Tasks Output:")
    print(result.stdout)
    if result.stderr:
        print("List Tasks Errors:")
        print(result.stderr)
    return result.returncode == 0


def test_complete_task():
    """Test completing a task."""
    result = subprocess.run([sys.executable, "-m", "src.main", "complete", "1"], 
                          capture_output=True, text=True)
    print("Complete Task Output:")
    print(result.stdout)
    if result.stderr:
        print("Complete Task Errors:")
        print(result.stderr)
    return result.returncode == 0


if __name__ == "__main__":
    print("Testing Todo Console App...")
    
    success = True
    success &= test_add_task()
    success &= test_list_tasks()
    success &= test_complete_task()
    
    if success:
        print("\nAll tests passed!")
    else:
        print("\nSome tests failed!")
        sys.exit(1)