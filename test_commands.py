"""Tests for the commands module."""

import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from commands import add_task, list_tasks, delete_task


@pytest.fixture
def temp_todo_dir():
    """Create a temporary .todo directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        todo_dir = Path(tmpdir) / ".todo"
        todo_dir.mkdir()
        yield todo_dir


def test_add_task(temp_todo_dir):
    """Test adding a task."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        task = add_task("Buy milk")
        assert task["id"] == 1
        assert task["title"] == "Buy milk"


def test_add_task_strips_whitespace(temp_todo_dir):
    """Test that add_task strips whitespace from title."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        task = add_task("  Buy milk  ")
        assert task["title"] == "Buy milk"


def test_add_task_raises_on_empty_title(temp_todo_dir):
    """Test that add_task raises error on empty title."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        with pytest.raises(ValueError, match="Please provide a task title"):
            add_task("")

        with pytest.raises(ValueError, match="Please provide a task title"):
            add_task("   ")


def test_list_tasks(temp_todo_dir):
    """Test listing tasks."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        add_task("Buy milk")
        add_task("Fix bug")

        tasks = list_tasks()
        assert len(tasks) == 2
        assert tasks[0]["title"] == "Buy milk"
        assert tasks[1]["title"] == "Fix bug"


def test_delete_task(temp_todo_dir):
    """Test deleting a task."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        add_task("Buy milk")
        add_task("Fix bug")

        delete_task(1)
        tasks = list_tasks()
        assert len(tasks) == 1
        assert tasks[0]["id"] == 2


def test_delete_task_raises_on_nonexistent_id(temp_todo_dir):
    """Test that delete_task raises error for nonexistent task."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        add_task("Buy milk")

        with pytest.raises(ValueError, match="Task 999 not found"):
            delete_task(999)
