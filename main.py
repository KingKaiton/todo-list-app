"""
Main Launcher for To-Do List Application
This script allows you to run the todo application in different modes:
CLI, GUI (Tkinter), or Web interface.
"""

import sys
import argparse
from todo_manager import TodoManager


def main():
    """Main function to launch the appropriate interface."""
    parser = argparse.ArgumentParser(
        description="To-Do List Application - Multiple Interfaces",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py cli                    # Run CLI interface with JSON storage
  python main.py gui                    # Run Tkinter GUI with JSON storage
  python main.py web                    # Run Web interface with JSON storage
  python main.py cli --sqlite           # Run CLI with SQLite storage
  python main.py web --port 8080        # Run Web interface on port 8080
  python main.py web --no-debug         # Run Web interface without debug mode
        """
    )
    
    parser.add_argument(
        'interface',
        choices=['cli', 'gui', 'web'],
        help='Interface type to run (cli/gui/web)'
    )
    
    parser.add_argument(
        '--sqlite', '--db',
        action='store_true',
        help='Use SQLite database instead of JSON file'
    )
    
    parser.add_argument(
        '--port',
        type=int,
        default=5000,
        help='Port for web interface (default: 5000)'
    )
    
    parser.add_argument(
        '--no-debug',
        action='store_true',
        help='Disable debug mode for web interface'
    )
    
    args = parser.parse_args()
    
    # Determine storage type
    storage_type = "sqlite" if args.sqlite else "json"
    
    print("=" * 60)
    print("           TO-DO LIST APPLICATION")
    print("=" * 60)
    print(f"Interface: {args.interface.upper()}")
    print(f"Storage: {storage_type.upper()}")
    print("=" * 60)
    
    try:
        if args.interface == 'cli':
            from todo_cli import TodoCLI
            app = TodoCLI(storage_type=storage_type)
            app.run()
            
        elif args.interface == 'gui':
            from todo_gui import TodoGUI
            app = TodoGUI(storage_type=storage_type)
            app.run()
            
        elif args.interface == 'web':
            from todo_web import app, todo_manager
            # Update the global todo_manager in web module
            import todo_web
            todo_web.todo_manager = TodoManager(storage_type=storage_type)
            
            debug = not args.no_debug
            print(f"Starting web server on http://localhost:{args.port}")
            print("Press Ctrl+C to stop the server")
            app.run(host='0.0.0.0', port=args.port, debug=debug)
            
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Goodbye! 👋")
    except ImportError as e:
        print(f"❌ Error importing required modules: {e}")
        print("Make sure all required packages are installed:")
        print("  For GUI: Tkinter (usually included with Python)")
        print("  For Web: pip install flask flask-cors")
    except Exception as e:
        print(f"❌ An error occurred: {e}")


if __name__ == "__main__":
    main()
