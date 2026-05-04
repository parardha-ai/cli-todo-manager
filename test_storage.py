"""Tests for the storage module."""

import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from storage import (
    get_tasks_file,
    ensure_tasks_file_exists,
    load_tasks,
    save_tasks,
    get_next_id,
)


@pytest.fixture
def temp_todo_dir(monkeypatch):
    """Create a temporary .todo directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        todo_dir = Path(tmpdir) / ".todo"
        todo_dir.mkdir()

        # Mock the home directory
        with patch("storage.Path.home", return_value=Path(tmpdir)):
            yield todo_dir


def test_ensure_tasks_file_exists_creates_file(temp_todo_dir, monkeypatch):
    """Test that ensure_tasks_file_exists creates the file and directory."""
    tasks_file = temp_todo_dir / "tasks.json"

    with patch("storage.Path.home", return_value=temp_todo_dir.parent):
        ensure_tasks_file_exists()
        assert tasks_file.exists()
        assert json.loads(tasks_file.read_text()) == []


def test_save_and_load_tasks(temp_todo_dir, monkeypatch):
    """Test saving and loading tasks."""
    with patch("storage.Path.home", return_value=temp_todo_dir.parent):
        ensure_tasks_file_exists()

        tasks = [{"id": 1, "title": "Buy milk"}, {"id": 2, "title": "Fix bug"}]
        save_tasks(tasks)

        loaded_tasks = load_tasks()
        assert loaded_tasks == tasks


def test_load_tasks_returns_empty_list_when_file_missing(temp_todo_dir, monkeypatch):
    """Test that load_tasks returns empty list if file doesn't exist."""
    with patch("storage.Path.home", return_value=temp_todo_dir.parent):
        tasks = load_tasks()
        assert tasks == []


def test_load_tasks_raises_on_corrupted_file(temp_todo_dir, monkeypatch):
    """Test that load_tasks raises error on corrupted JSON."""
    with patch("storage.Path.home", return_value=temp_todo_dir.parent):
        ensure_tasks_file_exists()
        tasks_file = temp_todo_dir / "tasks.json"
        tasks_file.write_text("invalid json{")

        with pytest.raises(RuntimeError, match="corrupted"):
            load_tasks()


def test_get_next_id_returns_one_for_empty_list():
    """Test that get_next_id returns 1 for empty task list."""
    assert get_next_id([]) == 1


def test_get_next_id_returns_max_plus_one():
    """Test that get_next_id returns max ID + 1."""
    tasks = [{"id": 1, "title": "Task 1"}, {"id": 3, "title": "Task 3"}]
    assert get_next_id(tasks) == 4
