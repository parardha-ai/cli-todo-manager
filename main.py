"""Entry point for the to-do manager CLI."""

import sys
import argparse
from commands import add_task, list_tasks, delete_task


def format_task_list(tasks: list) -> str:
    """Format tasks as a numbered list."""
    if not tasks:
        return "No tasks."

    lines = []
    for task in tasks:
        lines.append(f"{task['id']}. {task['title']}")

    return "\n".join(lines)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A simple to-do manager for the command line",
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", nargs="+", help="Task title")

    # List command
    subparsers.add_parser("list", help="List all tasks")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()

    try:
        if args.command == "add":
            title = " ".join(args.title)
            task = add_task(title)
            print(f"Task added: {task['title']} (ID: {task['id']})")

        elif args.command == "list":
            tasks = list_tasks()
            print(format_task_list(tasks))

        elif args.command == "delete":
            delete_task(args.id)
            print(f"Task {args.id} deleted")

        else:
            parser.print_help()

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
