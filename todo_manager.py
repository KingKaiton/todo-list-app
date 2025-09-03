"""
To-Do List Application - Core Manager Class
This module contains the main TodoManager class that handles all todo operations
with persistent storage using JSON.
"""

import json
import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional


class Task:
    """Represents a single task in the to-do list."""
    
    def __init__(self, task_id: int, description: str, completed: bool = False, 
                 created_at: str = None):
        self.id = task_id
        self.description = description
        self.completed = completed
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self) -> Dict:
        """Convert task to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        """Create Task instance from dictionary."""
        return cls(
            task_id=data['id'],
            description=data['description'],
            completed=data['completed'],
            created_at=data.get('created_at')
        )
    
    def __str__(self) -> str:
        status = "✓" if self.completed else "○"
        return f"{status} [{self.id}] {self.description} ({self.created_at})"


class TodoManager:
    """Core class for managing to-do list operations with persistent storage."""
    
    def __init__(self, storage_type: str = "json", db_file: str = "todo.db", 
                 json_file: str = "todo.json"):
        self.storage_type = storage_type
        self.db_file = db_file
        self.json_file = json_file
        self.tasks: List[Task] = []
        self._next_id = 1
        
        # Initialize storage
        if storage_type == "sqlite":
            self._init_sqlite()
        else:
            self._init_json()
        
        self.load_tasks()
    
    def _init_sqlite(self):
        """Initialize SQLite database."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                description TEXT NOT NULL,
                completed BOOLEAN DEFAULT FALSE,
                created_at TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
    
    def _init_json(self):
        """Initialize JSON file if it doesn't exist."""
        if not os.path.exists(self.json_file):
            with open(self.json_file, 'w') as f:
                json.dump([], f)
    
    def add_task(self, description: str) -> Task:
        """Add a new task to the list."""
        task = Task(self._next_id, description)
        self.tasks.append(task)
        self._next_id += 1
        self.save_tasks()
        return task
    
    def complete_task(self, task_id: int) -> bool:
        """Mark a task as completed."""
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                self.save_tasks()
                return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task from the list."""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                self.save_tasks()
                return True
        return False
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return self.tasks.copy()
    
    def get_pending_tasks(self) -> List[Task]:
        """Get all pending (not completed) tasks."""
        return [task for task in self.tasks if not task.completed]
    
    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks."""
        return [task for task in self.tasks if task.completed]
    
    def save_tasks(self):
        """Save tasks to persistent storage."""
        if self.storage_type == "sqlite":
            self._save_to_sqlite()
        else:
            self._save_to_json()
    
    def load_tasks(self):
        """Load tasks from persistent storage."""
        if self.storage_type == "sqlite":
            self._load_from_sqlite()
        else:
            self._load_from_json()
        
        # Update next_id
        if self.tasks:
            self._next_id = max(task.id for task in self.tasks) + 1
    
    def _save_to_json(self):
        """Save tasks to JSON file."""
        with open(self.json_file, 'w') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=2)
    
    def _load_from_json(self):
        """Load tasks from JSON file."""
        try:
            with open(self.json_file, 'r') as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(task_data) for task_data in data]
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []
    
    def _save_to_sqlite(self):
        """Save tasks to SQLite database."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # Clear existing tasks
        cursor.execute('DELETE FROM tasks')
        
        # Insert all tasks
        for task in self.tasks:
            cursor.execute('''
                INSERT INTO tasks (id, description, completed, created_at)
                VALUES (?, ?, ?, ?)
            ''', (task.id, task.description, task.completed, task.created_at))
        
        conn.commit()
        conn.close()
    
    def _load_from_sqlite(self):
        """Load tasks from SQLite database."""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('SELECT id, description, completed, created_at FROM tasks')
            rows = cursor.fetchall()
            
            self.tasks = []
            for row in rows:
                task = Task(row[0], row[1], bool(row[2]), row[3])
                self.tasks.append(task)
            
            conn.close()
        except sqlite3.Error:
            self.tasks = []
    
    def clear_completed_tasks(self):
        """Remove all completed tasks."""
        self.tasks = [task for task in self.tasks if not task.completed]
        self.save_tasks()
    
    def get_stats(self) -> Dict[str, int]:
        """Get statistics about tasks."""
        total = len(self.tasks)
        completed = len(self.get_completed_tasks())
        pending = len(self.get_pending_tasks())
        
        return {
            'total': total,
            'completed': completed,
            'pending': pending
        }
