"""Task storage module for JSON file I/O."""

import json
import os
from pathlib import Path
from typing import List, Dict


def get_tasks_file() -> Path:
    """Get the path to the tasks file."""
    home = Path.home()
    todo_dir = home / ".todo"
    return todo_dir / "tasks.json"


def ensure_tasks_file_exists() -> None:
    """Create the tasks file and directory if they don't exist."""
    tasks_file = get_tasks_file()
    tasks_file.parent.mkdir(parents=True, exist_ok=True)

    if not tasks_file.exists():
        tasks_file.write_text(json.dumps([]))


def load_tasks() -> List[Dict]:
    """Load all tasks from the JSON file."""
    tasks_file = get_tasks_file()

    if not tasks_file.exists():
        return []

    try:
        content = tasks_file.read_text()
        return json.loads(content)
    except json.JSONDecodeError:
        raise RuntimeError("Task file is corrupted. Please check ~/.todo/tasks.json")


def save_tasks(tasks: List[Dict]) -> None:
    """Save tasks to the JSON file."""
    tasks_file = get_tasks_file()
    tasks_file.write_text(json.dumps(tasks, indent=2))


def get_next_id(tasks: List[Dict]) -> int:
    """Get the next task ID."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1
