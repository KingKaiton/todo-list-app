# 📝 To-Do List Application

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

A comprehensive, feature-rich to-do list application written in Python with multiple interfaces: **Command Line Interface (CLI)**, **Tkinter GUI**, and **Web-based interface**. Features beautiful animations, persistent storage, and cross-platform compatibility.

![Demo](https://img.shields.io/badge/demo-live-brightgreen.svg)

## ✨ Screenshots

### 🌐 Web Interface
- Beautiful animated blue gradient background
- Responsive design for mobile and desktop
- Smooth animations and hover effects

### 🖼️ GUI Interface
- Modern Tkinter interface
- Real-time task management
- Statistics dashboard

### 💻 CLI Interface
- Interactive menu system
- Colored output with emojis
- Full feature support

## 🚀 Features

- ✅ **Multiple Interfaces**: CLI, GUI (Tkinter), and Web
- ✅ **Task Management**: Add, complete, delete, and filter tasks
- ✅ **Persistent Storage**: JSON file or SQLite database options
- ✅ **Beautiful UI**: Animated backgrounds and smooth transitions
- ✅ **Statistics**: Track completion rates and task counts  
- ✅ **Cross-Platform**: Works on Windows, macOS, and Linux
- ✅ **REST API**: Full API for web interface integration
- ✅ **Responsive Design**: Mobile-friendly web interface
- ✅ **Real-time Updates**: All interfaces update immediately

## 🛠️ Technologies Used

- **Backend**: Python 3.7+
- **Web Framework**: Flask + Flask-CORS
- **GUI**: Tkinter
- **Database**: SQLite3, JSON
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: CSS Grid, Flexbox, Animations

## 📦 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/todo-list-app.git
cd todo-list-app
```

### 2. Set Up Python Environment
```bash
# The application will automatically create a virtual environment
# Or create manually:
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🎯 Quick Start

### Option 1: Interactive Quick Start (Recommended)
```bash
python quickstart.py
```

### Option 2: Direct Launch
```bash
# CLI Interface
python main.py cli

# GUI Interface
python main.py gui

# Web Interface
python main.py web
```

### Option 3: Individual Files
```bash
# Run specific interface directly
python todo_cli.py
python todo_gui.py  
python todo_web.py
```

## 🔧 Usage Examples

### Command Line Interface
```bash
# JSON storage (default)
python main.py cli

# SQLite storage
python main.py cli --sqlite
```

### Web Interface
```bash
# Default settings (port 5000, debug mode)
python main.py web

# Custom port
python main.py web --port 8080

# Production mode
python main.py web --no-debug

# SQLite storage
python main.py web --sqlite
```

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Main web interface |
| `GET` | `/api/tasks` | Get all tasks |
| `GET` | `/api/tasks?filter=pending` | Get pending tasks |
| `GET` | `/api/tasks?filter=completed` | Get completed tasks |
| `POST` | `/api/tasks` | Add new task |
| `PUT` | `/api/tasks/{id}/complete` | Mark task complete |
| `DELETE` | `/api/tasks/{id}` | Delete task |
| `DELETE` | `/api/tasks/completed` | Clear completed tasks |
| `GET` | `/api/stats` | Get statistics |

### API Example
```javascript
// Add a new task
fetch('/api/tasks', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ description: 'My new task' })
});

// Get all tasks
fetch('/api/tasks')
    .then(response => response.json())
    .then(data => console.log(data.tasks));
```

## 📁 Project Structure

```
📁 todo-list-app/
├── 🚀 main.py              # Main application launcher
├── 🎯 quickstart.py        # Interactive quick start guide
├── 🧠 todo_manager.py      # Core business logic & OOP classes
├── 💻 todo_cli.py          # Command-line interface
├── 🖼️ todo_gui.py          # Tkinter GUI interface
├── 🌐 todo_web.py          # Flask web application
├── 🧪 test_app.py          # Comprehensive test suite
├── 📖 README.md            # Documentation (this file)
├── 📦 requirements.txt     # Python dependencies
├── 🚫 .gitignore           # Git ignore file
├── 💾 todo.json            # JSON storage (auto-created)
└── 🗄️ todo.db              # SQLite database (auto-created)
```

## 🏗️ Architecture & Design Patterns

### Core Classes
```python
class Task:
    """Represents individual tasks with ID, description, status, timestamp"""
    
class TodoManager:
    """Core business logic with storage abstraction"""
    - Supports multiple storage backends (JSON/SQLite)
    - CRUD operations with data validation
    - Statistics and filtering capabilities
```

### Interface Implementations
- **TodoCLI**: Command-line interface with menu system
- **TodoGUI**: Tkinter-based graphical interface  
- **Flask Routes**: RESTful web API with HTML interface

## 🎨 Features Showcase

### 🌊 Animated Web Interface
- **Dynamic Background**: Multi-layered blue gradient animation
- **Smooth Transitions**: CSS animations for all interactions
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Updates**: AJAX-powered task management

### 💡 Smart CLI Interface  
- **Interactive Menus**: Intuitive navigation system
- **Input Validation**: Comprehensive error handling
- **Visual Feedback**: Emojis and colored output
- **Storage Switching**: Runtime storage type changes

### 🖥️ Modern GUI Interface
- **Professional Styling**: Modern Tkinter theming
- **Live Statistics**: Real-time task completion tracking
- **Filtering Options**: View tasks by status
- **Auto-save**: Background data persistence

## 🧪 Testing

Run the comprehensive test suite:
```bash
python test_app.py
```

Tests include:
- ✅ Core functionality validation
- ✅ Storage system testing (JSON & SQLite)
- ✅ Interface import verification
- ✅ Error handling validation

## 🚀 Deployment

### Local Development
```bash
# Development server with auto-reload
python main.py web --port 5000
```

### Production Deployment
```bash
# Production mode (no debug)
python main.py web --no-debug --port 80
```

For production deployment, consider:
- Using a WSGI server like Gunicorn
- Setting up reverse proxy with Nginx
- Configuring environment variables
- Using PostgreSQL for larger datasets

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Guidelines
- Follow PEP 8 style guidelines
- Add tests for new features
- Update documentation as needed
- Ensure cross-platform compatibility

## 📋 Requirements

- **Python**: 3.7 or higher
- **Dependencies**: Listed in `requirements.txt`
- **Storage**: File system access for JSON/SQLite
- **Network**: Port access for web interface (default: 5000)

## 🐛 Troubleshooting

### Common Issues

**Import Errors**
```bash
# Install missing packages
pip install flask flask-cors
```

**Permission Errors**
```bash
# Ensure write permissions for storage files
chmod 755 .
```

**Port Already in Use**
```bash
# Use different port
python main.py web --port 8080
```

## 🔮 Future Enhancements

- [ ] User authentication system
- [ ] Task categories and tags
- [ ] Due dates and reminders
- [ ] File attachments
- [ ] Team collaboration features
- [ ] Mobile app (React Native)
- [ ] Cloud synchronization
- [ ] Advanced reporting and analytics

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Acknowledgments

- Thanks to the Python community for excellent documentation
- Flask framework for making web development simple
- Tkinter for cross-platform GUI capabilities
- SQLite for lightweight database functionality

## ⭐ Star History

If you found this project helpful, please consider giving it a star! ⭐

---

**Happy Task Management! 📝✨**

Made with ❤️ and Python 🐍
