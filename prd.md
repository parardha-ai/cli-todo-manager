# To-Do Manager CLI - Product Requirements Document

## Problem Statement

Users need a simple, lightweight way to manage their to-do tasks from the command line. Existing task management tools often require complex setup, multiple flags, or GUI interfaces, making them cumbersome for developers and power users who work primarily in terminal environments. There is a need for a minimal, portable task management solution that can be accessed quickly without leaving the terminal.

## Solution

Build a lightweight command-line to-do manager that provides three core operations: adding tasks, listing all tasks, and deleting completed tasks. The solution stores tasks in a simple JSON format in a hidden directory in the user's home directory, making it portable across projects and easily accessible from anywhere.

## User Stories

1. As a developer, I want to add a task from the command line, so that I can quickly capture ideas without interrupting my workflow.

2. As a user, I want to view all my tasks at any time, so that I can see what I need to do next.

3. As a user, I want to delete a task by its ID, so that I can remove completed or no longer relevant tasks.

4. As a developer, I want the tool to be portable across different projects, so that I maintain a single task list regardless of where I'm working.

5. As a user, I want the tool to be available globally from any directory, so that I don't need to navigate to a specific location to use it.

6. As a user, I want clear error messages when something goes wrong, so that I understand what needs to be fixed.

7. As a user, I want the tool to handle missing task files gracefully, so that I can use it on a fresh system without manual setup.

8. As a user, I want my tasks to persist between sessions, so that my task list is preserved when I close the terminal.

9. As a developer, I want the tool to have minimal dependencies, so that installation and maintenance are simple.

10. As a user, I want to see tasks in a clear, numbered format, so that I can easily reference them by ID.

11. As a developer, I want the installation process to be straightforward, so that new users can set up the tool quickly.

12. As a user, I want the tool to work consistently across different terminal environments, so that my workflow is uninterrupted regardless of shell.

13. As a developer, I want the tool to be maintainable and extensible, so that new features can be added without major refactoring.

14. As a user, I want the tool to fail fast with clear error messages, so that I immediately know when something is wrong.

15. As a developer, I want to be confident the tool works correctly, so that I can rely on it for my workflow.

## Implementation Decisions

### Architecture & Structure
- The tool will be implemented as a modular Python application with clear separation of concerns between argument parsing, command logic, and file storage.
- The codebase will be organized into distinct modules: a main entry point, a commands module for business logic, and a storage module for file I/O.

### Storage & Data
- Tasks will be stored in JSON format at `~/.todo/tasks.json` to balance human readability with structured data that's easy to parse and extend.
- The task schema will be minimal, containing only an `id` (incrementing number) and `title` (string) to keep the system simple while allowing room for future expansion.
- Task IDs will be generated as incrementing numbers (1, 2, 3, ...) rather than UUIDs for simplicity and human readability.
- If the tasks file is missing, it will be created automatically with an empty array.
- Corrupted task files will result in a clear error message; no automatic repair or backups will be implemented.

### Command Interface
- The tool will expose three main commands: `todo add "Task title"`, `todo list`, and `todo delete <id>`.
- The command interface will be kept simple without complex flags or modifiers.
- Command output will be minimal and clear: a numbered list for `list` and simple status messages for `add` and `delete`.

### Installation
- Installation will be handled via an `install.sh` script that creates the `~/.todo/` directory, copies the application code to `~/.todo/app/`, and creates a symlink or wrapper script at `/usr/local/bin/todo`.
- This approach avoids the complexity of package management tools while remaining straightforward and user-friendly.

### Error Handling
- The tool will implement simple error handling with clear, user-friendly messages.
- Non-existent task IDs will return "Task <id> not found".
- Missing task titles will return "Please provide a task title".
- Unknown commands will return "Unknown command. Use: add, list, delete".
- All errors will exit with code 1 for consistent shell integration.

### Language & Dependencies
- Python will be used for implementation due to its simplicity for file I/O, built-in JSON support, and straightforward argument parsing.
- Dependencies will be minimized; the solution will rely primarily on Python standard library with `argparse` for argument parsing and `pytest` for testing.

## Testing Decisions

### Testing Philosophy
Good tests for this tool should focus on external behavior and integration rather than implementation details. Tests should verify that the correct output is produced and the correct files are created or modified, without being brittle about internal implementation choices.

### Modules to Test
- **Command Logic**: Tests will verify that `add`, `list`, and `delete` commands produce correct output and modify the task file appropriately.
- **Storage Module**: Tests will verify that tasks are correctly read from and written to the JSON file, including edge cases like missing files and corrupted data.
- **Error Cases**: Tests will verify that appropriate error messages and exit codes are returned for invalid input, missing tasks, and missing files.

### Testing Approach
- Unit tests will be implemented using `pytest` for clarity and ease of use.
- Tests will use temporary task files or fixtures to avoid side effects and ensure test isolation.
- Prior art for similar CLI tool tests can be found in other Python CLI projects; the testing structure will follow standard pytest patterns.

## Out of Scope

- Task descriptions or additional metadata beyond title
- Priority levels, due dates, or other task attributes
- Recurring tasks or task dependencies
- Sharing tasks between users
- Web interface or GUI
- Synchronization with external services
- Advanced search or filtering capabilities
- Task categories or tags (initial release)
- Import/export to other formats (initial release)
- Task editing (users can delete and re-add instead)
- Batch operations

## Further Notes

- The design prioritizes simplicity and minimal dependencies to make the tool easy to install, maintain, and use.
- Future enhancements could include additional metadata, task filtering/search, or even a simple TUI (text user interface), but the initial implementation intentionally keeps the scope small.
- The modular structure of the codebase allows for future extensibility without major refactoring.
- The tool is designed to be self-contained and portable, with no external service dependencies or network calls.
