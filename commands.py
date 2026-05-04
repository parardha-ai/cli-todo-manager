"""Command implementations for the to-do manager."""

from typing import List, Dict
from storage import load_tasks, save_tasks, get_next_id, ensure_tasks_file_exists


def add_task(title: str) -> Dict:
    """Add a new task and return the created task."""
    if not title or not title.strip():
        raise ValueError("Please provide a task title")

    ensure_tasks_file_exists()
    tasks = load_tasks()
    task_id = get_next_id(tasks)

    task = {"id": task_id, "title": title.strip()}
    tasks.append(task)
    save_tasks(tasks)

    return task


def list_tasks() -> List[Dict]:
    """Return all tasks."""
    ensure_tasks_file_exists()
    return load_tasks()


def delete_task(task_id: int) -> None:
    """Delete a task by ID."""
    ensure_tasks_file_exists()
    tasks = load_tasks()

    task_to_delete = None
    for task in tasks:
        if task["id"] == task_id:
            task_to_delete = task
            break

    if not task_to_delete:
        raise ValueError(f"Task {task_id} not found")

    tasks.remove(task_to_delete)
    save_tasks(tasks)
