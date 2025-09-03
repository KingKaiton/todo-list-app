"""
Flask Web Interface for To-Do List Application
This module provides a RESTful API and web interface using Flask.
"""

from flask import Flask, jsonify, request, render_template_string
from flask_cors import CORS
from todo_manager import TodoManager
import json


app = Flask(__name__)
CORS(app)

# Initialize the todo manager
todo_manager = TodoManager(storage_type="json")

# HTML template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>To-Do List Web App</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(45deg, #1e3c72, #2a5298, #1e3c72, #4a90e2);
            background-size: 400% 400%;
            animation: gradientShift 8s ease infinite;
            min-height: 100vh;
        }
        
        @keyframes gradientShift {
            0% {
                background-position: 0% 50%;
            }
            50% {
                background-position: 100% 50%;
            }
            100% {
                background-position: 0% 50%;
            }
        }
        
        .container {
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .header {
            text-align: center;
            color: white;
            margin-bottom: 30px;
            animation: fadeInDown 1s ease-out;
        }
        
        @keyframes fadeInDown {
            0% {
                opacity: 0;
                transform: translateY(-30px);
            }
            100% {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            animation: pulse 2s ease-in-out infinite;
        }
        
        @keyframes pulse {
            0%, 100% {
                transform: scale(1);
            }
            50% {
                transform: scale(1.05);
            }
        }
        
        .main-card {
            background: white;
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            animation: slideUp 1s ease-out;
            backdrop-filter: blur(10px);
            background: rgba(255, 255, 255, 0.95);
        }
        
        @keyframes slideUp {
            0% {
                opacity: 0;
                transform: translateY(50px);
            }
            100% {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .add-task-section {
            margin-bottom: 30px;
        }
        
        .add-task-section h2 {
            color: #1e3c72;
            margin-bottom: 15px;
            animation: fadeIn 1.5s ease-out;
        }
        
        @keyframes fadeIn {
            0% {
                opacity: 0;
            }
            100% {
                opacity: 1;
            }
        }
        
        .input-group {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }
        
        #taskInput {
            flex: 1;
            padding: 12px;
            border: 2px solid #e1e5e9;
            border-radius: 8px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        
        #taskInput:focus {
            outline: none;
            border-color: #1e3c72;
            transform: scale(1.02);
            box-shadow: 0 0 15px rgba(30, 60, 114, 0.3);
        }
        
        .btn {
            padding: 12px 20px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
            font-weight: 500;
            transition: all 0.3s;
        }
        
        .btn-primary {
            background: linear-gradient(45deg, #1e3c72, #2a5298);
            color: white;
            position: relative;
            overflow: hidden;
        }
        
        .btn-primary::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
            transition: left 0.5s;
        }
        
        .btn-primary:hover::before {
            left: 100%;
        }
        
        .btn-primary:hover {
            background: linear-gradient(45deg, #2a5298, #4a90e2);
            transform: translateY(-3px);
            box-shadow: 0 5px 15px rgba(30, 60, 114, 0.4);
        }
        
        .btn-secondary {
            background: #6c757d;
            color: white;
        }
        
        .btn-secondary:hover {
            background: #5a6268;
        }
        
        .btn-success {
            background: #28a745;
            color: white;
        }
        
        .btn-success:hover {
            background: #218838;
        }
        
        .btn-danger {
            background: #dc3545;
            color: white;
        }
        
        .btn-danger:hover {
            background: #c82333;
        }
        
        .btn-small {
            padding: 6px 12px;
            font-size: 14px;
        }
        
        .filters {
            margin-bottom: 20px;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }
        
        .task-list {
            margin-bottom: 20px;
        }
        
        .task-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 15px;
            border: 1px solid #e1e5e9;
            border-radius: 8px;
            margin-bottom: 10px;
            background: #f8f9fa;
            transition: all 0.3s ease;
            animation: slideInLeft 0.5s ease-out;
        }
        
        @keyframes slideInLeft {
            0% {
                opacity: 0;
                transform: translateX(-30px);
            }
            100% {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        .task-item:hover {
            background: linear-gradient(135deg, #e9ecef, #f8f9fa);
            transform: translateY(-2px) scale(1.02);
            box-shadow: 0 5px 20px rgba(30, 60, 114, 0.15);
            border-color: #2a5298;
        }
        
        .task-item.completed {
            background: linear-gradient(135deg, #d4edda, #c3e6cb);
            border-color: #28a745;
            animation: completedGlow 1s ease-in-out;
        }
        
        @keyframes completedGlow {
            0% {
                box-shadow: 0 0 5px rgba(40, 167, 69, 0.5);
            }
            50% {
                box-shadow: 0 0 20px rgba(40, 167, 69, 0.8);
            }
            100% {
                box-shadow: 0 0 5px rgba(40, 167, 69, 0.5);
            }
        }
        
        .task-content {
            flex: 1;
            display: flex;
            flex-direction: column;
        }
        
        .task-description {
            font-size: 16px;
            font-weight: 500;
            margin-bottom: 5px;
        }
        
        .task-description.completed {
            text-decoration: line-through;
            color: #6c757d;
        }
        
        .task-meta {
            font-size: 12px;
            color: #6c757d;
        }
        
        .task-actions {
            display: flex;
            gap: 5px;
        }
        
        .status-badge {
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 12px;
            font-weight: 500;
            margin-right: 10px;
        }
        
        .status-pending {
            background: #fff3cd;
            color: #856404;
            border: 1px solid #ffeaa7;
        }
        
        .status-completed {
            background: #d1ecf1;
            color: #0c5460;
            border: 1px solid #bee5eb;
        }
        
        .stats {
            display: flex;
            justify-content: space-around;
            background: linear-gradient(135deg, #f8f9fa, #e9ecef);
            border-radius: 8px;
            padding: 20px;
            margin-top: 20px;
            animation: slideUp 1.2s ease-out;
            box-shadow: 0 5px 15px rgba(30, 60, 114, 0.1);
        }
        
        .stat-item {
            text-align: center;
            animation: fadeIn 1s ease-out;
        }
        
        .stat-item:nth-child(1) { animation-delay: 0.1s; }
        .stat-item:nth-child(2) { animation-delay: 0.2s; }
        .stat-item:nth-child(3) { animation-delay: 0.3s; }
        .stat-item:nth-child(4) { animation-delay: 0.4s; }
        
        .stat-number {
            font-size: 2em;
            font-weight: bold;
            color: #1e3c72;
            animation: countUp 1s ease-out;
        }
        
        @keyframes countUp {
            0% {
                transform: scale(0.5);
                opacity: 0;
            }
            100% {
                transform: scale(1);
                opacity: 1;
            }
        }
        
        .stat-label {
            color: #6c757d;
            font-size: 14px;
        }
        
        .empty-state {
            text-align: center;
            color: #6c757d;
            padding: 40px;
            animation: float 3s ease-in-out infinite;
        }
        
        @keyframes float {
            0%, 100% {
                transform: translateY(0);
            }
            50% {
                transform: translateY(-10px);
            }
        }
        
        .loading {
            text-align: center;
            color: #1e3c72;
            padding: 20px;
            animation: loadingPulse 1.5s ease-in-out infinite;
        }
        
        @keyframes loadingPulse {
            0%, 100% {
                opacity: 0.6;
                transform: scale(1);
            }
            50% {
                opacity: 1;
                transform: scale(1.1);
            }
        }
        
        @media (max-width: 600px) {
            .container {
                padding: 10px;
            }
            
            .input-group {
                flex-direction: column;
            }
            
            .filters {
                justify-content: center;
            }
            
            .task-item {
                flex-direction: column;
                align-items: flex-start;
                gap: 10px;
            }
            
            .task-actions {
                width: 100%;
                justify-content: flex-end;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📝 To-Do List Manager</h1>
            <p>Organize your tasks efficiently</p>
        </div>
        
        <div class="main-card">
            <!-- Add Task Section -->
            <div class="add-task-section">
                <h2>Add New Task</h2>
                <div class="input-group">
                    <input type="text" id="taskInput" placeholder="Enter your task description..." maxlength="200">
                    <button class="btn btn-primary" onclick="addTask()">Add Task</button>
                </div>
            </div>
            
            <!-- Filters Section -->
            <div class="filters">
                <button class="btn btn-secondary" onclick="filterTasks('all')">All Tasks</button>
                <button class="btn btn-secondary" onclick="filterTasks('pending')">Pending</button>
                <button class="btn btn-secondary" onclick="filterTasks('completed')">Completed</button>
                <button class="btn btn-danger btn-small" onclick="clearCompleted()">Clear Completed</button>
            </div>
            
            <!-- Task List -->
            <div class="task-list" id="taskList">
                <div class="loading">Loading tasks...</div>
            </div>
            
            <!-- Statistics -->
            <div class="stats" id="stats"></div>
        </div>
    </div>

    <script>
        let currentFilter = 'all';
        
        // Load tasks on page load
        document.addEventListener('DOMContentLoaded', function() {
            loadTasks();
            
            // Add enter key support for task input
            document.getElementById('taskInput').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    addTask();
                }
            });
        });
        
        async function loadTasks() {
            try {
                const response = await fetch('/api/tasks');
                const data = await response.json();
                
                if (data.success) {
                    displayTasks(data.tasks);
                    updateStats(data.stats);
                } else {
                    showError('Failed to load tasks');
                }
            } catch (error) {
                showError('Error loading tasks: ' + error.message);
            }
        }
        
        async function addTask() {
            const taskInput = document.getElementById('taskInput');
            const description = taskInput.value.trim();
            
            if (!description) {
                alert('Please enter a task description!');
                return;
            }
            
            try {
                const response = await fetch('/api/tasks', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ description: description })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    taskInput.value = '';
                    loadTasks();
                    showSuccess('Task added successfully!');
                } else {
                    showError('Failed to add task: ' + data.message);
                }
            } catch (error) {
                showError('Error adding task: ' + error.message);
            }
        }
        
        async function completeTask(taskId) {
            try {
                const response = await fetch(`/api/tasks/${taskId}/complete`, {
                    method: 'PUT'
                });
                
                const data = await response.json();
                
                if (data.success) {
                    loadTasks();
                    showSuccess('Task completed!');
                } else {
                    showError('Failed to complete task: ' + data.message);
                }
            } catch (error) {
                showError('Error completing task: ' + error.message);
            }
        }
        
        async function deleteTask(taskId) {
            if (!confirm('Are you sure you want to delete this task?')) {
                return;
            }
            
            try {
                const response = await fetch(`/api/tasks/${taskId}`, {
                    method: 'DELETE'
                });
                
                const data = await response.json();
                
                if (data.success) {
                    loadTasks();
                    showSuccess('Task deleted!');
                } else {
                    showError('Failed to delete task: ' + data.message);
                }
            } catch (error) {
                showError('Error deleting task: ' + error.message);
            }
        }
        
        async function filterTasks(filter) {
            currentFilter = filter;
            
            try {
                let url = '/api/tasks';
                if (filter !== 'all') {
                    url += `?filter=${filter}`;
                }
                
                const response = await fetch(url);
                const data = await response.json();
                
                if (data.success) {
                    displayTasks(data.tasks);
                } else {
                    showError('Failed to filter tasks');
                }
            } catch (error) {
                showError('Error filtering tasks: ' + error.message);
            }
        }
        
        async function clearCompleted() {
            if (!confirm('Are you sure you want to delete all completed tasks?')) {
                return;
            }
            
            try {
                const response = await fetch('/api/tasks/completed', {
                    method: 'DELETE'
                });
                
                const data = await response.json();
                
                if (data.success) {
                    loadTasks();
                    showSuccess(`Cleared ${data.count} completed tasks!`);
                } else {
                    showError('Failed to clear completed tasks: ' + data.message);
                }
            } catch (error) {
                showError('Error clearing completed tasks: ' + error.message);
            }
        }
        
        function displayTasks(tasks) {
            const taskList = document.getElementById('taskList');
            
            if (tasks.length === 0) {
                taskList.innerHTML = '<div class="empty-state">No tasks found. Add a task to get started!</div>';
                return;
            }
            
            const tasksHtml = tasks.map(task => `
                <div class="task-item ${task.completed ? 'completed' : ''}">
                    <div class="task-content">
                        <div class="task-description ${task.completed ? 'completed' : ''}">${escapeHtml(task.description)}</div>
                        <div class="task-meta">
                            <span class="status-badge ${task.completed ? 'status-completed' : 'status-pending'}">
                                ${task.completed ? '✓ Completed' : '○ Pending'}
                            </span>
                            ID: ${task.id} | Created: ${task.created_at}
                        </div>
                    </div>
                    <div class="task-actions">
                        ${!task.completed ? `<button class="btn btn-success btn-small" onclick="completeTask(${task.id})">Complete</button>` : ''}
                        <button class="btn btn-danger btn-small" onclick="deleteTask(${task.id})">Delete</button>
                    </div>
                </div>
            `).join('');
            
            taskList.innerHTML = tasksHtml;
        }
        
        function updateStats(stats) {
            const statsDiv = document.getElementById('stats');
            const completionRate = stats.total > 0 ? ((stats.completed / stats.total) * 100).toFixed(1) : 0;
            
            statsDiv.innerHTML = `
                <div class="stat-item">
                    <div class="stat-number">${stats.total}</div>
                    <div class="stat-label">Total Tasks</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">${stats.pending}</div>
                    <div class="stat-label">Pending</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">${stats.completed}</div>
                    <div class="stat-label">Completed</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">${completionRate}%</div>
                    <div class="stat-label">Completion Rate</div>
                </div>
            `;
        }
        
        function showSuccess(message) {
            // Simple alert for now - could be replaced with toast notifications
            console.log('Success:', message);
        }
        
        function showError(message) {
            alert('Error: ' + message);
            console.error('Error:', message);
        }
        
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
    </script>
</body>
</html>
"""


# API Routes
@app.route('/')
def index():
    """Serve the main web interface."""
    return render_template_string(HTML_TEMPLATE)


@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks or filtered tasks."""
    try:
        filter_type = request.args.get('filter', 'all')
        
        if filter_type == 'pending':
            tasks = todo_manager.get_pending_tasks()
        elif filter_type == 'completed':
            tasks = todo_manager.get_completed_tasks()
        else:
            tasks = todo_manager.get_all_tasks()
        
        stats = todo_manager.get_stats()
        
        return jsonify({
            'success': True,
            'tasks': [task.to_dict() for task in tasks],
            'stats': stats
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/tasks', methods=['POST'])
def add_task():
    """Add a new task."""
    try:
        data = request.get_json()
        description = data.get('description', '').strip()
        
        if not description:
            return jsonify({'success': False, 'message': 'Description is required'}), 400
        
        task = todo_manager.add_task(description)
        return jsonify({
            'success': True,
            'task': task.to_dict(),
            'message': 'Task added successfully'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/tasks/<int:task_id>/complete', methods=['PUT'])
def complete_task(task_id):
    """Mark a task as completed."""
    try:
        if todo_manager.complete_task(task_id):
            return jsonify({
                'success': True,
                'message': 'Task completed successfully'
            })
        else:
            return jsonify({'success': False, 'message': 'Task not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task."""
    try:
        if todo_manager.delete_task(task_id):
            return jsonify({
                'success': True,
                'message': 'Task deleted successfully'
            })
        else:
            return jsonify({'success': False, 'message': 'Task not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/tasks/completed', methods=['DELETE'])
def clear_completed_tasks():
    """Clear all completed tasks."""
    try:
        completed_tasks = todo_manager.get_completed_tasks()
        count = len(completed_tasks)
        todo_manager.clear_completed_tasks()
        
        return jsonify({
            'success': True,
            'count': count,
            'message': f'Cleared {count} completed tasks'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """Get task statistics."""
    try:
        stats = todo_manager.get_stats()
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


if __name__ == '__main__':
    import sys
    
    # Parse command line arguments
    port = 5000
    debug = True
    storage_type = "json"
    
    for arg in sys.argv[1:]:
        if arg.startswith('--port='):
            port = int(arg.split('=')[1])
        elif arg == '--no-debug':
            debug = False
        elif arg in ['--sqlite', '--db']:
            storage_type = "sqlite"
    
    # Initialize todo manager with specified storage
    todo_manager = TodoManager(storage_type=storage_type)
    
    print(f"Starting To-Do List Web Server...")
    print(f"Storage type: {storage_type}")
    print(f"Open your browser and go to: http://localhost:{port}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
