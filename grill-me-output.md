# To-Do Manager CLI - Design Decisions

## Project Overview
A command-line to-do manager with add, list, and delete task features.

---

## Architecture Decisions

### 1. **Task Storage Format**
- **Decision:** JSON
- **Rationale:** Safer and easier to extend later; can add fields without rewriting parser

### 2. **Task Schema**
- **Decision:** Minimal
- **Fields:** `id` (number), `title` (string)
- **Rationale:** Keep it simple; room to grow without unnecessary complexity

### 3. **Command-Line Interface**
- **Decision:** Three main commands
  - `todo add "Task title"` — add a new task
  - `todo list` — show all tasks
  - `todo delete <id>` — remove a task by ID
- **Rationale:** Simple, straightforward, no flags or extra complexity

### 4. **File Location**
- **Decision:** `~/.todo/tasks.json`
- **Rationale:** 
  - Centralized (one file for all tasks)
  - Hidden away (not cluttering user's home)
  - Portable across projects and directories

### 5. **ID Generation**
- **Decision:** Incrementing numbers (1, 2, 3, ...)
- **Rationale:** Simple, human-readable, no UUID library needed

### 6. **List Output Format**
- **Decision:** Simple numbered list
  ```
  1. Buy milk
  2. Fix bug
  3. Call mom
  ```
- **Rationale:** Clean and minimal; matches our schema (only id + title available)

### 7. **Technology Stack**
- **Language:** Python
- **Rationale:** Simple file I/O, built-in JSON, easy argument parsing, minimal dependencies

### 8. **Installation Method**
- **Decision:** `install.sh` script that:
  1. Creates `~/.todo/` directory
  2. Copies project to `~/.todo/app/`
  3. Creates symlink/wrapper at `/usr/local/bin/todo`
- **Rationale:** Simple and straightforward; avoids `pip` complexity

### 9. **Error Handling**
- **Decision:** Simple error messages, exit code 1
  - Non-existent task: "Task <id> not found"
  - Missing title: "Please provide a task title"
  - Unknown command: "Unknown command. Use: add, list, delete"
- **Rationale:** Fail fast, clear feedback to user

### 10. **Project Structure**
- **Decision:** Modular approach
  ```
  todo/
  ├── main.py       # entry point, argument parsing
  ├── commands.py   # add/list/delete logic
  ├── storage.py    # JSON file I/O
  ├── __init__.py
  ├── test_*.py     # test files
  ├── install.sh    # installation script
  └── README.md
  ```
- **Rationale:** Cleaner separation of concerns; easier to test and extend

### 11. **Edge Cases & Robustness**
- **Decision:** Simple approach
  - If `~/.todo/tasks.json` missing: create with `[]`
  - If corrupted: crash with clear error message
  - No auto-repair or backups
- **Rationale:** Keep it simple; user can manually fix if needed

### 12. **Testing**
- **Decision:** Unit tests with `pytest`
- **Test Coverage:**
  - Adding tasks
  - Listing tasks
  - Deleting tasks
  - Error cases (invalid input, missing file, etc.)
- **Rationale:** Safety net for future modifications

---

## Outstanding Decisions (if needed)
- Argument parsing library: `argparse` (built-in, standard)
- Documentation: README.md
- Help/version flags: TBD
