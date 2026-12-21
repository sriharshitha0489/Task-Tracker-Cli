# Task Tracker CLI

A simple and efficient Command-Line Interface (CLI) application built using Python to manage and track daily tasks. The application allows users to create, update, delete, and organize tasks based on their current status.

Tasks are stored locally in a JSON file, ensuring that data persists between program executions.

## Features

- **Add Tasks:** Create new tasks with unique IDs and timestamps.
- **Update Tasks:** Modify the description of existing tasks.
- **Delete Tasks:** Remove tasks using their unique IDs.
- **Mark as In Progress:** Change a task's status to `in-progress`.
- **Mark as Done:** Mark completed tasks as `done`.
- **List All Tasks:** Display all available tasks.
- **Filter Tasks:** View tasks based on their status:
  - `todo`
  - `in-progress`
  - `done`
- **Persistent Storage:** Automatically creates and maintains a JSON file to store task information.
- **Error Handling:** Handles invalid commands, missing tasks, empty descriptions, and invalid JSON data.

## Technologies Used

- **Programming Language:** Python
- **argparse:** Handles command-line arguments and subcommands.
- **json:** Reads and writes task data in JSON format.
- **os:** Handles file existence checks.
- **datetime:** Generates task creation and modification timestamps.

All modules used are part of Python's standard library. No external libraries or frameworks are required.

## Project Structure

```text
task_tracker_cli/
│
├── main.py          # Main application logic
├── tasks.json       # JSON file for task storage
└── README.md        # Project documentation
```

*Note: `tasks.json` is created automatically when the application is executed for the first time.*

## Getting Started

### Prerequisites

- Python 3.8 or later
- A terminal or command prompt
- A code editor (VS Code recommended)

### Installation

1. Clone the repository:

```bash
git clone <your-repository-url>
```

2. Navigate to the project directory:

```bash
cd task_tracker_cli
```

3. Run the application:

```bash
python main.py
```

No additional package installation is required.

## Usage

The application accepts commands and arguments through the terminal.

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

Display completed tasks:

```bash
python main.py list done
```

Display pending tasks:

```bash
python main.py list todo
```

Display tasks currently in progress:

```bash
python main.py list in-progress
```

## Task Data Structure

Each task is stored as a dictionary in the JSON file with the following properties:

| Property | Description |
|---|---|
| `id` | Unique identifier for each task |
| `description` | Description of the task |
| `status` | Current task status (`todo`, `in-progress`, `done`) |
| `createdAt` | Date and time when the task was created |
| `updatedAt` | Date and time when the task was last modified |

### Sample JSON Data

```json
[
    {
        "id": 1,
        "description": "Buy groceries",
        "status": "todo",
        "createdAt": "2026-12-21T10:00:00",
        "updatedAt": "2026-12-21T10:00:00"
    },
    {
        "id": 2,
        "description": "Complete Python project",
        "status": "done",
        "createdAt": "2026-12-21T10:15:00",
        "updatedAt": "2026-12-21T11:00:00"
    }
]
```

## Error Handling

The application includes basic error handling to ensure reliable execution.

- Prevents empty task descriptions.
- Validates task IDs.
- Displays an error when a requested task does not exist.
- Handles invalid JSON data.
- Creates the JSON storage file automatically if it does not exist.
- Uses argparse to handle invalid commands and arguments.

## Concepts Learned

This project demonstrates practical Python programming concepts, including:

- Command-line argument parsing using `argparse`.
- File handling and filesystem operations.
- JSON serialization and deserialization.
- Lists and dictionaries.
- Functions and modular programming.
- Conditional statements and loops.
- List comprehensions.
- Exception handling.
- Working with date and time.

## Future Improvements

Potential enhancements for future versions include:

- Add task priorities (Low, Medium, High).
- Add due dates and deadlines.
- Search tasks by keywords.
- Sort tasks by creation date or priority.
- Support a custom command named `task-cli`.
- Add unit tests for individual operations.

## Author

**J. Sri Harshitha**

A Python project developed to practice command-line application development, file handling, JSON data management, and modular programming.

---

*Built with Python.*
