# Task Tracker CLI

A command-line task management application developed using Python. This application helps users organize daily activities by creating, updating, deleting, and tracking tasks through different completion statuses.

Tasks are stored locally in a JSON file, ensuring data persistence between executions.

## Project Reference

**Roadmap.sh Project:** https://roadmap.sh/projects/task-tracker

## Features

- **Add Tasks:** Create new tasks with unique IDs.
- **Update Tasks:** Modify existing task descriptions.
- **Delete Tasks:** Remove tasks using their IDs.
- **Mark as In Progress:** Track tasks currently being worked on.
- **Mark as Done:** Mark completed tasks.
- **List All Tasks:** Display all available tasks.
- **Filter Tasks:** Display tasks based on their status (`todo`, `in-progress`, or `done`).
- **JSON Storage:** Automatically create and maintain a JSON file for persistent data storage.
- **Error Handling:** Handle invalid commands, missing tasks, empty descriptions, and invalid JSON data.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| argparse | Command-line argument parsing |
| json | JSON data storage and retrieval |
| os | File system operations |
| datetime | Date and time management |

**Dependencies:** No external libraries or frameworks are required. The project uses Python's built-in modules.

## Project Structure

```text
task_tracker_cli/
│
├── main.py       # Main application logic
├── tasks.json    # Task data storage
└── README.md     # Project documentation
```

*Note: The `tasks.json` file is automatically created when the application runs for the first time.*

## Getting Started

### Prerequisites

- Python 3.8 or later
- Git (optional)
- A code editor such as Visual Studio Code

### Installation

1. Clone the repository:

```bash
git clone <your-repository-url>
```

2. Navigate to the project directory:

```bash
cd task_tracker_cli
```

3. Run the application using Python:

```bash
python main.py <command> [arguments]
```

## Usage

### 1. Add a Task

```bash
python main.py add "Buy groceries"
```

**Output:**
```text
Task added successfully (ID: 1)
```

### 2. Update a Task

```bash
python main.py update 1 "Buy groceries and cook dinner"
```

Updates the description of the task with ID 1.

### 3. Delete a Task

```bash
python main.py delete 1
```

Deletes the task with ID 1.

### 4. Mark a Task as In Progress

```bash
python main.py mark-in-progress 1
```

Changes the status of task 1 to `in-progress`.

### 5. Mark a Task as Done

```bash
python main.py mark-done 1
```

Changes the status of task 1 to `done`.

### 6. List All Tasks

```bash
python main.py list
```

Displays all available tasks.

### 7. List Tasks by Status

**Completed tasks:**
```bash
python main.py list done
```

**Pending tasks:**
```bash
python main.py list todo
```

**Tasks currently in progress:**
```bash
python main.py list in-progress
```

## Task Data Structure

Each task contains the following properties:

| Property | Description |
|---|---|
| `id` | Unique identifier for the task |
| `description` | Description of the task |
| `status` | Current status (`todo`, `in-progress`, `done`) |
| `createdAt` | Date and time when the task was created |
| `updatedAt` | Date and time when the task was last updated |

### Sample JSON Structure

```json
[
    {
        "id": 1,
        "description": "Buy groceries",
        "status": "todo",
        "createdAt": "2026-12-21T10:00:00",
        "updatedAt": "2026-12-21T10:00:00"
    }
]
```

## Error Handling

The application handles common errors and edge cases:

- Prevents empty task descriptions.
- Validates task IDs.
- Displays appropriate messages when a task is not found.
- Handles invalid JSON data.
- Automatically creates the JSON file if it does not exist.
- Handles invalid commands and arguments using `argparse`.

## Concepts Learned

This project helped practice the following Python concepts:

- Command-line argument parsing using `argparse`.
- File handling and filesystem operations.
- JSON serialization and deserialization.
- Lists and dictionaries.
- Functions and modular programming.
- Conditional statements and loops.
- List comprehensions.
- Exception handling.
- Working with date and time.

## Future Enhancements

- Add task priorities.
- Introduce due dates and deadlines.
- Implement task searching.
- Add sorting functionality.
- Improve terminal output formatting.
- Add unit testing.

## Author

**J. Sri Harshitha**

Developed as part of the Python programming learning journey and the Roadmap.sh Task Tracker project.

**Project Link:** https://roadmap.sh/projects/task-tracker

---

*Built with Python | CLI Application | JSON File Storage*
