
import argparse
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


# Get current date and time
def get_time():
    return datetime.now().isoformat(timespec="seconds")


# Read tasks from JSON file
def load_tasks():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)
        return []

    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid task data format")

        return tasks

    except (json.JSONDecodeError, ValueError):
        print("Error: tasks.json contains invalid data.")
        raise SystemExit(1)


# Save tasks into JSON file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add a new task
def add_task(description):
    tasks = load_tasks()

    new_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": get_time(),
        "updatedAt": get_time()
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task added successfully (ID: {new_id})")


# Update an existing task
def update_task(task_id, description):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            task["updatedAt"] = get_time()
            save_tasks(tasks)
            print("Task updated successfully.")
            return

    print("Task not found.")


# Delete a task
def delete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully.")
            return

    print("Task not found.")


# Change task status
def mark_task(task_id, status):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = get_time()
            save_tasks(tasks)
            print(f"Task marked as {status}.")
            return

    print("Task not found.")


# Display tasks
def list_tasks(status=None):
    tasks = load_tasks()

    if status:
        tasks = [task for task in tasks if task["status"] == status]

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print("-------------------------")
        print(f"ID: {task['id']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print(f"Created: {task['createdAt']}")
        print(f"Updated: {task['updatedAt']}")

    print("-------------------------")


# Command-line argument parser
def main():
    parser = argparse.ArgumentParser(
        description="Task Tracker CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add command
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("description")

    # Update command
    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("id", type=int)
    update_parser.add_argument("description")

    # Delete command
    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    # Mark in progress
    progress_parser = subparsers.add_parser("mark-in-progress")
    progress_parser.add_argument("id", type=int)

    # Mark done
    done_parser = subparsers.add_parser("mark-done")
    done_parser.add_argument("id", type=int)

    # List command
    list_parser = subparsers.add_parser("list")
    list_parser.add_argument(
        "status",
        nargs="?",
        choices=["done", "todo", "in-progress"]
    )

    args = parser.parse_args()

    if args.command == "add":
        if not args.description.strip():
            parser.error("Description cannot be empty.")
        add_task(args.description)

    elif args.command == "update":
        if not args.description.strip():
            parser.error("Description cannot be empty.")
        if args.id <= 0:
            parser.error("ID must be positive.")
        update_task(args.id, args.description)

    elif args.command == "delete":
        if args.id <= 0:
            parser.error("ID must be positive.")
        delete_task(args.id)

    elif args.command == "mark-in-progress":
        if args.id <= 0:
            parser.error("ID must be positive.")
        mark_task(args.id, "in-progress")

    elif args.command == "mark-done":
        if args.id <= 0:
            parser.error("ID must be positive.")
        mark_task(args.id, "done")

    elif args.command == "list":
        list_tasks(args.status)


if __name__ == "__main__":
    main()
