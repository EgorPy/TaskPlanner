# TaskPlanner

TaskPlanner is a console-based task planning application written in Python.
The application focuses strictly on the currently implemented functionality,
with a clean separation between core logic and the command-line interface.

---

## Overview

TaskPlanner allows you to manage a list of tasks directly from the terminal.
Each task contains structured metadata and is automatically sorted to show
the most relevant tasks first.

The application stores tasks in a local JSON file and logs all operations
with timestamps.

---

## Current Features

- Console (CLI) interface
- Task creation with:
  - automatic creation timestamp
  - text description
  - optional priority
  - optional deadline
- Task completion tracking
- Task removal
- Automatic task sorting by:
  1. Priority (descending)
  2. Deadline (ascending)
  3. Creation time (ascending)
- Command registry (no conditional command parsing)
- Numeric and text command aliases
- Centralized logging to a file
- Graceful exit on Ctrl+C (KeyboardInterrupt)
- Multi-language support with centralized messages

---

## Project Structure

```

taskplanner/
│
├── main.py        CLI entry point and command registry
├── planner.py    Core task management logic
├── models.py     Task data model
├── storage.py    JSON-based persistence layer
├── logger.py     File-based logger with timestamps
├── messages.py   User-facing messages
└── tasks.json    Task storage file

```

---

## Requirements

- Python 3.9 or higher
- No external dependencies

---

## Running the Application

From the project root:

```

python main.py

```

On startup, the application displays all active tasks sorted by relevance,
followed by a short hint:

```

type help for user manual

```

---

## Commands

Each command can be entered either as a number or as a text command.

### Show active tasks

```

1
show_tasks

```

Displays all tasks that are not completed, sorted by priority, deadline,
and creation time.

---

### Add a task

```

2 <text> [priority|max] [deadline]
add_task <text> [priority|max] [deadline]

```

- `text` is required
- `priority` is optional
- `deadline` is optional and must be in `YYYY-MM-DD` format

Examples:

```

add_task Write documentation
add_task Write documentation 2
add_task Write documentation 2026-03-01
add_task Write documentation max 2026-03-01

```

---

### Mark a task as done

```

3 <id>
mark_task_done <id>

```

Marks the task with the given ID as completed and records the completion time.

---

### Remove a task

```

4 <id>
remove_task <id>

```

Permanently removes the task with the given ID.

---

### Help

```

help

```

Displays the built-in user manual with available commands.

---

### Exit

```

exit

```

Exits the application.

---

## Priority Behavior

- Priority is optional
- All tasks share the same default priority if none is specified
- If `max` is used as priority:
  - The new task receives `(current maximum priority + 1)`
  - Existing tasks retain their original priority values
- This ensures that only the new task becomes the highest-priority task

---

## Deadline Behavior

- Deadlines are optional
- Format: `YYYY-MM-DD`
- Tasks without deadlines are treated as the lowest urgency during sorting

---

## Task Sorting Rules

Active tasks are always sorted using the following rules:

1. Higher priority first
2. Earlier deadline first
3. Earlier creation time first

Completed tasks are not shown in the default task list.

---

## Logging

All task operations are logged to `taskplanner.log` with timestamps.

Example log entries:

```

[2026-01-11 17:04:12] add: 3
[2026-01-11 17:06:45] done: 1

```

---

## Data Storage

- Tasks are stored locally in `tasks.json`
- Data is automatically created on the first run
- All changes are immediately persisted to disk

---

## User Interface Text

All user-facing text is stored in `messages.py`.
This allows easy modification of wording without changing application logic.
