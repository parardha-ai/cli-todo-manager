"""Tests for the main CLI module."""

import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from main import main, format_task_list


def test_format_task_list_empty():
    """Test formatting an empty task list."""
    output = format_task_list([])
    assert output == "No tasks."


def test_format_task_list_with_tasks():
    """Test formatting tasks as a numbered list."""
    tasks = [
        {"id": 1, "title": "Buy milk"},
        {"id": 2, "title": "Fix bug"},
        {"id": 3, "title": "Call mom"},
    ]
    output = format_task_list(tasks)
    assert output == "1. Buy milk\n2. Fix bug\n3. Call mom"


@pytest.fixture
def temp_todo_dir():
    """Create a temporary .todo directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        todo_dir = Path(tmpdir) / ".todo"
        todo_dir.mkdir()
        yield todo_dir


def test_add_command(temp_todo_dir, capsys, monkeypatch):
    """Test the add command."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        monkeypatch.setattr(
            "sys.argv", ["todo", "add", "Buy", "milk"]
        )
        main()
        captured = capsys.readouterr()
        assert "Task added" in captured.out
        assert "Buy milk" in captured.out


def test_list_command(temp_todo_dir, capsys, monkeypatch):
    """Test the list command."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        # Add a task first
        monkeypatch.setattr("sys.argv", ["todo", "add", "Buy", "milk"])
        main()

        # Now list
        monkeypatch.setattr("sys.argv", ["todo", "list"])
        main()
        captured = capsys.readouterr()
        assert "Buy milk" in captured.out


def test_delete_command(temp_todo_dir, capsys, monkeypatch):
    """Test the delete command."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        # Add a task first
        monkeypatch.setattr("sys.argv", ["todo", "add", "Buy", "milk"])
        main()

        # Delete it
        monkeypatch.setattr("sys.argv", ["todo", "delete", "1"])
        main()
        captured = capsys.readouterr()
        assert "Task 1 deleted" in captured.out


def test_add_command_with_quoted_string(temp_todo_dir, capsys, monkeypatch):
    """Test the add command with a quoted string."""
    with patch("storage.get_tasks_file", return_value=temp_todo_dir / "tasks.json"):
        monkeypatch.setattr("sys.argv", ["todo", "add", "Buy", "milk", "and", "eggs"])
        main()
        captured = capsys.readouterr()
        assert "Buy milk and eggs" in captured.out
