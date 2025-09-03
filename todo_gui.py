"""
Tkinter GUI Interface for To-Do List Application
This module provides a graphical user interface using Tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from todo_manager import TodoManager
import threading
import time


class TodoGUI:
    """Tkinter GUI for the to-do list application."""
    
    def __init__(self, storage_type: str = "json"):
        self.todo_manager = TodoManager(storage_type=storage_type)
        
        # Create main window
        self.root = tk.Tk()
        self.root.title("To-Do List Manager")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        self.setup_ui()
        self.refresh_task_list()
        
        # Auto-save timer
        self.setup_auto_save()
    
    def setup_ui(self):
        """Set up the user interface components."""
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(main_frame, text="📝 To-Do List Manager", 
                               font=("Arial", 18, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Top frame for add task
        add_frame = ttk.LabelFrame(main_frame, text="Add New Task", padding=10)
        add_frame.pack(fill="x", pady=(0, 10))
        
        # Task entry
        entry_frame = ttk.Frame(add_frame)
        entry_frame.pack(fill="x")
        
        ttk.Label(entry_frame, text="Task:").pack(side="left")
        self.task_entry = ttk.Entry(entry_frame, font=("Arial", 11))
        self.task_entry.pack(side="left", fill="x", expand=True, padx=(5, 10))
        self.task_entry.bind("<Return>", lambda e: self.add_task())
        
        self.add_button = ttk.Button(entry_frame, text="Add Task", command=self.add_task)
        self.add_button.pack(side="right")
        
        # Task list frame
        list_frame = ttk.LabelFrame(main_frame, text="Tasks", padding=10)
        list_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        # Task list with scrollbar
        list_container = ttk.Frame(list_frame)
        list_container.pack(fill="both", expand=True)
        
        # Treeview for tasks
        columns = ("ID", "Description", "Status", "Created")
        self.task_tree = ttk.Treeview(list_container, columns=columns, show="headings", height=15)
        
        # Configure columns
        self.task_tree.heading("ID", text="ID")
        self.task_tree.heading("Description", text="Description")
        self.task_tree.heading("Status", text="Status")
        self.task_tree.heading("Created", text="Created")
        
        self.task_tree.column("ID", width=50, anchor="center")
        self.task_tree.column("Description", width=400)
        self.task_tree.column("Status", width=100, anchor="center")
        self.task_tree.column("Created", width=150, anchor="center")
        
        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(list_container, orient="vertical", command=self.task_tree.yview)
        self.task_tree.configure(yscrollcommand=scrollbar.set)
        
        self.task_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill="x")
        
        # Action buttons
        ttk.Button(button_frame, text="Complete Task", 
                  command=self.complete_task).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="Delete Task", 
                  command=self.delete_task).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="Clear Completed", 
                  command=self.clear_completed).pack(side="left", padx=(0, 5))
        
        # Filter buttons
        ttk.Separator(button_frame, orient="vertical").pack(side="left", fill="y", padx=10)
        ttk.Button(button_frame, text="All Tasks", 
                  command=lambda: self.filter_tasks("all")).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="Pending", 
                  command=lambda: self.filter_tasks("pending")).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="Completed", 
                  command=lambda: self.filter_tasks("completed")).pack(side="left", padx=(0, 5))
        
        # Statistics and settings
        ttk.Separator(button_frame, orient="vertical").pack(side="left", fill="y", padx=10)
        ttk.Button(button_frame, text="Statistics", 
                  command=self.show_statistics).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="Settings", 
                  command=self.show_settings).pack(side="right")
        
        # Status bar
        self.status_var = tk.StringVar()
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief="sunken", anchor="w")
        status_bar.pack(fill="x", pady=(10, 0))
        
        self.update_status()
    
    def setup_auto_save(self):
        """Set up automatic saving every 30 seconds."""
        def auto_save():
            while True:
                time.sleep(30)
                if hasattr(self, 'todo_manager'):
                    self.todo_manager.save_tasks()
        
        auto_save_thread = threading.Thread(target=auto_save, daemon=True)
        auto_save_thread.start()
    
    def add_task(self):
        """Add a new task."""
        description = self.task_entry.get().strip()
        if description:
            task = self.todo_manager.add_task(description)
            self.task_entry.delete(0, tk.END)
            self.refresh_task_list()
            self.update_status(f"Added task: {description}")
            messagebox.showinfo("Success", f"Task added: {description}")
        else:
            messagebox.showwarning("Warning", "Task description cannot be empty!")
    
    def complete_task(self):
        """Mark selected task as completed."""
        selection = self.task_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to complete!")
            return
        
        item = selection[0]
        task_id = int(self.task_tree.item(item, "values")[0])
        
        if self.todo_manager.complete_task(task_id):
            self.refresh_task_list()
            self.update_status(f"Completed task ID: {task_id}")
            messagebox.showinfo("Success", f"Task {task_id} marked as completed!")
        else:
            messagebox.showerror("Error", f"Failed to complete task {task_id}")
    
    def delete_task(self):
        """Delete selected task."""
        selection = self.task_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            return
        
        item = selection[0]
        task_id = int(self.task_tree.item(item, "values")[0])
        task_desc = self.task_tree.item(item, "values")[1]
        
        if messagebox.askyesno("Confirm Delete", 
                              f"Are you sure you want to delete task:\n'{task_desc}'?"):
            if self.todo_manager.delete_task(task_id):
                self.refresh_task_list()
                self.update_status(f"Deleted task ID: {task_id}")
                messagebox.showinfo("Success", f"Task {task_id} deleted!")
            else:
                messagebox.showerror("Error", f"Failed to delete task {task_id}")
    
    def clear_completed(self):
        """Clear all completed tasks."""
        completed_tasks = self.todo_manager.get_completed_tasks()
        if not completed_tasks:
            messagebox.showinfo("Info", "No completed tasks to clear!")
            return
        
        if messagebox.askyesno("Confirm Clear", 
                              f"Are you sure you want to delete {len(completed_tasks)} completed tasks?"):
            self.todo_manager.clear_completed_tasks()
            self.refresh_task_list()
            self.update_status(f"Cleared {len(completed_tasks)} completed tasks")
            messagebox.showinfo("Success", f"Cleared {len(completed_tasks)} completed tasks!")
    
    def filter_tasks(self, filter_type):
        """Filter tasks by type."""
        if filter_type == "all":
            tasks = self.todo_manager.get_all_tasks()
        elif filter_type == "pending":
            tasks = self.todo_manager.get_pending_tasks()
        elif filter_type == "completed":
            tasks = self.todo_manager.get_completed_tasks()
        else:
            tasks = self.todo_manager.get_all_tasks()
        
        self.refresh_task_list(tasks)
        self.update_status(f"Showing {filter_type} tasks ({len(tasks)} items)")
    
    def show_statistics(self):
        """Show task statistics."""
        stats = self.todo_manager.get_stats()
        completion_rate = 0
        if stats['total'] > 0:
            completion_rate = (stats['completed'] / stats['total']) * 100
        
        stats_msg = f"""Task Statistics:
        
Total tasks: {stats['total']}
Completed: {stats['completed']}
Pending: {stats['pending']}
Completion rate: {completion_rate:.1f}%

Storage type: {self.todo_manager.storage_type.upper()}"""
        
        messagebox.showinfo("Task Statistics", stats_msg)
    
    def show_settings(self):
        """Show settings dialog."""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Settings")
        settings_window.geometry("300x200")
        settings_window.resizable(False, False)
        
        # Storage type selection
        ttk.Label(settings_window, text="Storage Type:").pack(pady=10)
        
        storage_var = tk.StringVar(value=self.todo_manager.storage_type)
        
        ttk.Radiobutton(settings_window, text="JSON File", 
                       variable=storage_var, value="json").pack()
        ttk.Radiobutton(settings_window, text="SQLite Database", 
                       variable=storage_var, value="sqlite").pack()
        
        def apply_settings():
            new_storage = storage_var.get()
            if new_storage != self.todo_manager.storage_type:
                self.todo_manager = TodoManager(storage_type=new_storage)
                self.refresh_task_list()
                self.update_status(f"Switched to {new_storage} storage")
                messagebox.showinfo("Settings", f"Switched to {new_storage} storage!")
            settings_window.destroy()
        
        button_frame = ttk.Frame(settings_window)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Apply", command=apply_settings).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", 
                  command=settings_window.destroy).pack(side="left", padx=5)
    
    def refresh_task_list(self, tasks=None):
        """Refresh the task list display."""
        # Clear current items
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        
        # Get tasks if not provided
        if tasks is None:
            tasks = self.todo_manager.get_all_tasks()
        
        # Add tasks to treeview
        for task in tasks:
            status = "✓ Completed" if task.completed else "○ Pending"
            self.task_tree.insert("", "end", values=(
                task.id, task.description, status, task.created_at
            ))
        
        self.update_status()
    
    def update_status(self, message=None):
        """Update the status bar."""
        if message:
            self.status_var.set(message)
        else:
            stats = self.todo_manager.get_stats()
            self.status_var.set(f"Total: {stats['total']} | "
                              f"Pending: {stats['pending']} | "
                              f"Completed: {stats['completed']}")
    
    def run(self):
        """Start the GUI application."""
        self.root.mainloop()


if __name__ == "__main__":
    import sys
    
    # Parse command line arguments for storage type
    storage_type = "json"  # default
    if len(sys.argv) > 1:
        if sys.argv[1].lower() in ["sqlite", "db"]:
            storage_type = "sqlite"
    
    # Run the GUI application
    app = TodoGUI(storage_type=storage_type)
    app.run()
