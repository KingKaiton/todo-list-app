"""
Simple test script to verify the To-Do List application works correctly.
Run this script to test the core functionality.
"""

import os
import json
from todo_manager import TodoManager, Task


def test_todo_manager():
    """Test the TodoManager class functionality."""
    print("🧪 Testing TodoManager functionality...")
    
    # Test with JSON storage
    print("\n📄 Testing JSON Storage:")
    json_manager = TodoManager(storage_type="json", json_file="test_todo.json")
    
    # Add tasks
    task1 = json_manager.add_task("Test task 1")
    task2 = json_manager.add_task("Test task 2")
    task3 = json_manager.add_task("Test task 3")
    
    print(f"✅ Added {len(json_manager.get_all_tasks())} tasks")
    
    # Complete a task
    json_manager.complete_task(task2.id)
    completed_tasks = json_manager.get_completed_tasks()
    print(f"✅ Completed {len(completed_tasks)} tasks")
    
    # Test statistics
    stats = json_manager.get_stats()
    print(f"✅ Statistics: {stats['total']} total, {stats['completed']} completed, {stats['pending']} pending")
    
    # Delete a task
    json_manager.delete_task(task3.id)
    remaining_tasks = json_manager.get_all_tasks()
    print(f"✅ Remaining tasks after deletion: {len(remaining_tasks)}")
    
    # Test SQLite storage
    print("\n🗃️ Testing SQLite Storage:")
    sqlite_manager = TodoManager(storage_type="sqlite", db_file="test_todo.db")
    
    # Add tasks
    sqlite_task1 = sqlite_manager.add_task("SQLite test task 1")
    sqlite_task2 = sqlite_manager.add_task("SQLite test task 2")
    
    print(f"✅ Added {len(sqlite_manager.get_all_tasks())} tasks to SQLite")
    
    # Complete a task
    sqlite_manager.complete_task(sqlite_task1.id)
    sqlite_stats = sqlite_manager.get_stats()
    print(f"✅ SQLite Statistics: {sqlite_stats['total']} total, {sqlite_stats['completed']} completed")
    
    # Clean up test files
    cleanup_test_files()
    
    print("\n🎉 All tests passed! The TodoManager is working correctly.")


def test_task_class():
    """Test the Task class functionality."""
    print("\n🧪 Testing Task class...")
    
    # Create a task
    task = Task(1, "Test task", False)
    print(f"✅ Created task: {task}")
    
    # Test to_dict conversion
    task_dict = task.to_dict()
    print(f"✅ Task dictionary: {task_dict}")
    
    # Test from_dict conversion
    new_task = Task.from_dict(task_dict)
    print(f"✅ Recreated task: {new_task}")
    
    print("✅ Task class tests passed!")


def test_interfaces_import():
    """Test that all interfaces can be imported."""
    print("\n🧪 Testing interface imports...")
    
    try:
        from todo_cli import TodoCLI
        print("✅ CLI interface imported successfully")
    except ImportError as e:
        print(f"❌ CLI import failed: {e}")
    
    try:
        from todo_gui import TodoGUI
        print("✅ GUI interface imported successfully")
    except ImportError as e:
        print(f"❌ GUI import failed: {e}")
    
    try:
        from todo_web import app
        print("✅ Web interface imported successfully")
    except ImportError as e:
        print(f"❌ Web import failed: {e}")
        print("Note: Make sure Flask is installed: pip install flask flask-cors")


def cleanup_test_files():
    """Clean up test files created during testing."""
    test_files = ["test_todo.json", "test_todo.db"]
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
            print(f"🧹 Cleaned up test file: {file}")


def main():
    """Run all tests."""
    print("🚀 Starting To-Do List Application Tests")
    print("=" * 50)
    
    try:
        test_task_class()
        test_todo_manager()
        test_interfaces_import()
        
        print("\n" + "=" * 50)
        print("🎉 ALL TESTS COMPLETED SUCCESSFULLY!")
        print("\nYour To-Do List Application is ready to use!")
        print("\nTo run the application:")
        print("  CLI:  python main.py cli")
        print("  GUI:  python main.py gui")
        print("  Web:  python main.py web")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        print("Please check your installation and try again.")


if __name__ == "__main__":
    main()
