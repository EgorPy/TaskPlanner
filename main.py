from activity import ActivityTracker
from ved3v_ascii_art import art
from planner import TaskPlanner
from storage import TaskStorage
from messages import MESSAGES
from logger import Logger


def validate_add_task(args):
    if not args:
        return False, "Task text is required"

    for a in args:
        if a == "max":
            continue
        if a.isdigit():
            continue
        if len(a) == 10 and a[4] == "-" and a[7] == "-":
            continue

    return True, None


def validate_id(args):
    if len(args) != 1 or not args[0].isdigit():
        return False, "Single numeric task id is required"
    return True, None


def show_tasks(planner, _):
    tasks = planner.active_tasks()
    if not tasks:
        print(MESSAGES["no_tasks"])
        return

    for t in tasks:
        print(
            MESSAGES["task_format"].format(
                id=t.id,
                priority=t.priority,
                text=t.text,
                created_at=t.created_at,
                deadline=t.deadline or "-"
            )
        )


def add_task(planner, args):
    text = []
    priority = None
    deadline = None

    for a in args:
        if a == "max" or a.isdigit():
            priority = a
        elif len(a) == 10 and a[4] == "-" and a[7] == "-":
            deadline = a
        else:
            text.append(a)

    planner.add_task(" ".join(text), priority, deadline)


def mark_done(planner, args):
    planner.mark_task_done(int(args[0]))


def remove_task(planner, args):
    planner.remove_task(int(args[0]))


COMMANDS = {
    "1": (show_tasks, None),
    "show_tasks": (show_tasks, None),

    "2": (add_task, validate_add_task),
    "add_task": (add_task, validate_add_task),

    "3": (mark_done, validate_id),
    "mark_task_done": (mark_done, validate_id),

    "4": (remove_task, validate_id),
    "remove_task": (remove_task, validate_id),
}


def main():
    planner = TaskPlanner(
        storage=TaskStorage("tasks.json"),
        logger=Logger(),
        tracker=ActivityTracker()
    )

    print(MESSAGES["welcome"])
    print(art)

    print(MESSAGES["current_tasks"])
    show_tasks(planner, None)
    print(MESSAGES["manual_hint"])

    try:
        while True:
            raw = input(MESSAGES["prompt"]).strip()
            if not raw:
                continue

            if raw in ("exit", "quit"):
                print(MESSAGES["exit"])
                break

            if raw == "help":
                print(MESSAGES["help"])
                continue

            cmd, *args = raw.split()
            entry = COMMANDS.get(cmd)

            if not entry:
                print(MESSAGES["unknown_command"])
                continue

            handler, validator = entry

            if validator:
                ok, error = validator(args)
                if not ok:
                    print(MESSAGES["validation_error"], error)
                    continue

            handler(planner, args)

    except KeyboardInterrupt:
        print()
        print(MESSAGES["exit"])


if __name__ == "__main__":
    main()
