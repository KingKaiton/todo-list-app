"""
CLI Interface for To-Do List Application
This module provides a command-line interface for the todo application.
"""

import sys
from todo_manager import TodoManager


class TodoCLI:
    """Command-line interface for the to-do list application."""
    
    def __init__(self, storage_type: str = "json"):
        self.todo_manager = TodoManager(storage_type=storage_type)
    
    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("           TO-DO LIST MANAGER")
        print("="*50)
        print("1. Add task")
        print("2. View all tasks")
        print("3. View pending tasks")
        print("4. View completed tasks")
        print("5. Complete task")
        print("6. Delete task")
        print("7. Clear completed tasks")
        print("8. Show statistics")
        print("9. Switch storage type")
        print("0. Exit")
        print("="*50)
    
    def display_tasks(self, tasks, title="Tasks"):
        """Display a list of tasks."""
        print(f"\n{title}:")
        print("-" * len(title + ":"))
        
        if not tasks:
            print("No tasks found.")
            return
        
        for task in tasks:
            print(f"  {task}")
    
    def add_task(self):
        """Add a new task."""
        description = input("Enter task description: ").strip()
        if description:
            task = self.todo_manager.add_task(description)
            print(f"✓ Task added: {task.description}")
        else:
            print("❌ Task description cannot be empty!")
    
    def complete_task(self):
        """Mark a task as completed."""
        pending_tasks = self.todo_manager.get_pending_tasks()
        if not pending_tasks:
            print("No pending tasks to complete.")
            return
        
        self.display_tasks(pending_tasks, "Pending Tasks")
        
        try:
            task_id = int(input("\nEnter task ID to complete: "))
            if self.todo_manager.complete_task(task_id):
                print(f"✓ Task {task_id} marked as completed!")
            else:
                print(f"❌ Task {task_id} not found!")
        except ValueError:
            print("❌ Please enter a valid task ID (number)!")
    
    def delete_task(self):
        """Delete a task."""
        all_tasks = self.todo_manager.get_all_tasks()
        if not all_tasks:
            print("No tasks to delete.")
            return
        
        self.display_tasks(all_tasks, "All Tasks")
        
        try:
            task_id = int(input("\nEnter task ID to delete: "))
            if self.todo_manager.delete_task(task_id):
                print(f"✓ Task {task_id} deleted!")
            else:
                print(f"❌ Task {task_id} not found!")
        except ValueError:
            print("❌ Please enter a valid task ID (number)!")
    
    def show_statistics(self):
        """Display task statistics."""
        stats = self.todo_manager.get_stats()
        print("\n📊 Task Statistics:")
        print("-" * 20)
        print(f"Total tasks: {stats['total']}")
        print(f"Completed: {stats['completed']}")
        print(f"Pending: {stats['pending']}")
        
        if stats['total'] > 0:
            completion_rate = (stats['completed'] / stats['total']) * 100
            print(f"Completion rate: {completion_rate:.1f}%")
    
    def clear_completed_tasks(self):
        """Clear all completed tasks."""
        completed_tasks = self.todo_manager.get_completed_tasks()
        if not completed_tasks:
            print("No completed tasks to clear.")
            return
        
        print(f"Found {len(completed_tasks)} completed tasks.")
        confirm = input("Are you sure you want to delete all completed tasks? (y/N): ")
        
        if confirm.lower() == 'y':
            self.todo_manager.clear_completed_tasks()
            print("✓ All completed tasks cleared!")
        else:
            print("Operation cancelled.")
    
    def switch_storage_type(self):
        """Switch between JSON and SQLite storage."""
        current_type = self.todo_manager.storage_type
        print(f"\nCurrent storage type: {current_type}")
        print("1. JSON file storage")
        print("2. SQLite database storage")
        
        try:
            choice = int(input("Choose storage type (1 or 2): "))
            if choice == 1:
                new_type = "json"
            elif choice == 2:
                new_type = "sqlite"
            else:
                print("❌ Invalid choice!")
                return
            
            if new_type != current_type:
                self.todo_manager = TodoManager(storage_type=new_type)
                print(f"✓ Switched to {new_type} storage!")
            else:
                print("Already using this storage type.")
        except ValueError:
            print("❌ Please enter 1 or 2!")
    
    def run(self):
        """Run the CLI application."""
        print("Welcome to the To-Do List Manager!")
        
        while True:
            try:
                self.display_menu()
                choice = input("\nEnter your choice (0-9): ").strip()
                
                if choice == '0':
                    print("Thank you for using To-Do List Manager! Goodbye! 👋")
                    break
                elif choice == '1':
                    self.add_task()
                elif choice == '2':
                    self.display_tasks(self.todo_manager.get_all_tasks(), "All Tasks")
                elif choice == '3':
                    self.display_tasks(self.todo_manager.get_pending_tasks(), "Pending Tasks")
                elif choice == '4':
                    self.display_tasks(self.todo_manager.get_completed_tasks(), "Completed Tasks")
                elif choice == '5':
                    self.complete_task()
                elif choice == '6':
                    self.delete_task()
                elif choice == '7':
                    self.clear_completed_tasks()
                elif choice == '8':
                    self.show_statistics()
                elif choice == '9':
                    self.switch_storage_type()
                else:
                    print("❌ Invalid choice! Please select 0-9.")
                
                # Pause before showing menu again
                if choice != '0':
                    input("\nPress Enter to continue...")
                    
            except KeyboardInterrupt:
                print("\n\nGoodbye! 👋")
                break
            except Exception as e:
                print(f"❌ An error occurred: {e}")
                input("Press Enter to continue...")


if __name__ == "__main__":
    # Parse command line arguments for storage type
    storage_type = "json"  # default
    if len(sys.argv) > 1:
        if sys.argv[1].lower() in ["sqlite", "db"]:
            storage_type = "sqlite"
    
    # Run the CLI application
    cli = TodoCLI(storage_type=storage_type)
    cli.run()
