"""
Setup script for Todo List Application
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="todo-list-app",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A comprehensive to-do list application with CLI, GUI, and Web interfaces",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/todo-list-app",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Office/Business :: Scheduling",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "todo-cli=todo_cli:main",
            "todo-gui=todo_gui:main",
            "todo-web=todo_web:main",
            "todo-app=main:main",
        ],
    },
    keywords="todo, task, management, cli, gui, web, flask, tkinter",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/todo-list-app/issues",
        "Source": "https://github.com/yourusername/todo-list-app",
        "Documentation": "https://github.com/yourusername/todo-list-app#readme",
    },
)
