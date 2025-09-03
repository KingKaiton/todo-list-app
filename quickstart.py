"""
Quick Start Guide - To-Do List Application
This script demonstrates how to use each interface of the application.
"""

import subprocess
import webbrowser
import time
import os


def show_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("           TO-DO LIST APPLICATION")
    print("              QUICK START GUIDE")
    print("="*60)
    print("Choose an interface to launch:")
    print()
    print("1. 🖥️  Command Line Interface (CLI)")
    print("2. 🖼️  Tkinter GUI Interface") 
    print("3. 🌐 Web Browser Interface")
    print("4. 📖 View README file")
    print("5. 🧪 Run tests")
    print("0. ❌ Exit")
    print("="*60)


def launch_cli():
    """Launch the CLI interface."""
    print("\n🚀 Launching CLI interface...")
    print("📝 Features: Interactive menu, task management, statistics")
    print("💡 Tip: Try different commands to explore all features!")
    print("\n" + "-"*50)
    
    try:
        # Get Python executable path
        python_path = os.path.join(os.getcwd(), ".venv", "Scripts", "python.exe")
        if not os.path.exists(python_path):
            python_path = "python"
        
        subprocess.run([python_path, "main.py", "cli"])
    except KeyboardInterrupt:
        print("\n👋 CLI interface closed.")
    except Exception as e:
        print(f"❌ Error launching CLI: {e}")


def launch_gui():
    """Launch the Tkinter GUI interface."""
    print("\n🚀 Launching Tkinter GUI interface...")
    print("📝 Features: Modern interface, drag & drop, statistics dashboard")
    print("💡 Tip: Use filters to view different task categories!")
    print("\n" + "-"*50)
    
    try:
        # Get Python executable path
        python_path = os.path.join(os.getcwd(), ".venv", "Scripts", "python.exe")
        if not os.path.exists(python_path):
            python_path = "python"
            
        subprocess.run([python_path, "main.py", "gui"])
    except KeyboardInterrupt:
        print("\n👋 GUI interface closed.")
    except Exception as e:
        print(f"❌ Error launching GUI: {e}")
        print("Note: Make sure Tkinter is installed (usually comes with Python)")


def launch_web():
    """Launch the web interface."""
    print("\n🚀 Launching Web interface...")
    print("📝 Features: Responsive design, REST API, mobile-friendly")
    print("💡 Tip: Try the interface on your mobile device too!")
    print("\n" + "-"*50)
    
    try:
        import threading
        import time
        
        # Get Python executable path
        python_path = os.path.join(os.getcwd(), ".venv", "Scripts", "python.exe")
        if not os.path.exists(python_path):
            python_path = "python"
        
        # Start web server in background
        def start_server():
            subprocess.run([python_path, "main.py", "web", "--port", "5000"])
        
        server_thread = threading.Thread(target=start_server, daemon=True)
        server_thread.start()
        
        # Wait a moment for server to start
        print("⏳ Starting web server...")
        time.sleep(3)
        
        # Open browser
        url = "http://localhost:5000"
        print(f"🌐 Opening browser at {url}")
        webbrowser.open(url)
        
        print("\n📘 Web server is running!")
        print("   URL: http://localhost:5000")
        print("   Press Ctrl+C to stop the server")
        
        # Keep the script running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 Web server stopped.")
            
    except Exception as e:
        print(f"❌ Error launching web interface: {e}")
        print("Note: Make sure Flask is installed: pip install flask flask-cors")


def view_readme():
    """Display the README file."""
    print("\n📖 Opening README file...")
    try:
        if os.name == 'nt':  # Windows
            os.startfile("README.md")
        elif os.name == 'posix':  # macOS and Linux
            subprocess.run(["open" if os.uname().sysname == "Darwin" else "xdg-open", "README.md"])
    except Exception as e:
        # If can't open with system, show content in terminal
        try:
            with open("README.md", 'r', encoding='utf-8') as f:
                content = f.read()
            print("\n" + "="*60)
            print(content)
            print("="*60)
        except Exception as e2:
            print(f"❌ Error opening README: {e2}")


def run_tests():
    """Run the test script."""
    print("\n🧪 Running application tests...")
    print("\n" + "-"*50)
    
    try:
        # Get Python executable path
        python_path = os.path.join(os.getcwd(), ".venv", "Scripts", "python.exe")
        if not os.path.exists(python_path):
            python_path = "python"
            
        subprocess.run([python_path, "test_app.py"])
    except Exception as e:
        print(f"❌ Error running tests: {e}")


def show_info():
    """Show application information."""
    print("\n📋 Application Information:")
    print("-" * 30)
    print("📁 Project Files:")
    files = [
        "main.py - Main launcher script",
        "todo_manager.py - Core todo logic", 
        "todo_cli.py - CLI interface",
        "todo_gui.py - Tkinter GUI",
        "todo_web.py - Web interface",
        "README.md - Full documentation",
        "requirements.txt - Python packages",
        "test_app.py - Test script"
    ]
    
    for file in files:
        print(f"  • {file}")
    
    print(f"\n💾 Storage Options:")
    print("  • JSON file storage (default)")
    print("  • SQLite database storage")
    
    print(f"\n🎯 Key Features:")
    features = [
        "Add, complete, and delete tasks",
        "Persistent storage (JSON/SQLite)", 
        "Task filtering and statistics",
        "Multiple interfaces (CLI/GUI/Web)",
        "Cross-platform compatibility",
        "REST API for web interface"
    ]
    
    for feature in features:
        print(f"  ✅ {feature}")


def main():
    """Main function to run the quick start guide."""
    while True:
        try:
            show_info()
            show_menu()
            
            choice = input("\nEnter your choice (0-5): ").strip()
            
            if choice == '0':
                print("\n👋 Thank you for using the To-Do List Application!")
                break
            elif choice == '1':
                launch_cli()
            elif choice == '2':
                launch_gui()
            elif choice == '3':
                launch_web()
            elif choice == '4':
                view_readme()
            elif choice == '5':
                run_tests()
            else:
                print("❌ Invalid choice! Please select 0-5.")
            
            input("\n⏎ Press Enter to continue...")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")
            input("⏎ Press Enter to continue...")


if __name__ == "__main__":
    print("🚀 Welcome to the To-Do List Application Quick Start Guide!")
    main()
