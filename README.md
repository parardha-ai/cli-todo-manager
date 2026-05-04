# To-Do Manager CLI

A lightweight, portable command-line task manager for developers and terminal enthusiasts.

## Features

- **Simple & Fast**: Three core commands to manage your tasks
- **Portable**: Access your tasks from any directory
- **Minimal Dependencies**: Pure Python with no external requirements
- **Persistent**: Tasks saved in `~/.todo/tasks.json`

## Installation

```bash
bash install.sh
```

The installer will:
1. Create `~/.todo/` directory
2. Copy the application to `~/.todo/app/`
3. Create a `todo` command available globally

## Usage

### Add a task

```bash
todo add "Buy milk"
todo add "Fix the authentication bug"
```

### List all tasks

```bash
todo list
```

Output:
```
1. Buy milk
2. Fix the authentication bug
```

### Delete a task

```bash
todo delete 1
```

## Development

### Running tests

```bash
pytest
```

Or run specific test files:

```bash
pytest test_storage.py
pytest test_commands.py
pytest test_main.py
```

### Project structure

```
todo/
├── main.py           # CLI entry point and argument parsing
├── commands.py       # Business logic (add, list, delete)
├── storage.py        # JSON file I/O
├── __init__.py       # Package initialization
├── test_*.py         # Test files
├── install.sh        # Installation script
└── README.md         # This file
```

## Architecture

### Storage Module (`storage.py`)

Handles all file I/O operations:
- `get_tasks_file()`: Returns path to `~/.todo/tasks.json`
- `ensure_tasks_file_exists()`: Creates directory and file if needed
- `load_tasks()`: Reads tasks from JSON
- `save_tasks()`: Writes tasks to JSON
- `get_next_id()`: Generates the next task ID

### Commands Module (`commands.py`)

Implements the three core operations:
- `add_task(title)`: Creates a new task
- `list_tasks()`: Returns all tasks
- `delete_task(id)`: Removes a task by ID

### Main Module (`main.py`)

Provides the CLI interface:
- Argument parsing with `argparse`
- Command routing
- Output formatting
- Error handling

## Task Schema

Tasks are stored as JSON objects with two fields:

```json
{
  "id": 1,
  "title": "Buy milk"
}
```

- `id`: Auto-incrementing integer (starting at 1)
- `title`: Task description (string)

## Error Handling

The tool provides clear error messages:

- **Unknown command**: Shows available commands
- **Empty title**: "Please provide a task title"
- **Task not found**: "Task <id> not found"
- **Corrupted file**: "Task file is corrupted. Please check ~/.todo/tasks.json"

All errors exit with code 1.

## Future Enhancements

Possible improvements for future versions:

- Task descriptions or additional metadata
- Priority levels or due dates
- Task categories or tags
- Advanced search/filtering
- Task editing
- TUI (Text User Interface)
- Synchronization with cloud services

## License

MIT
