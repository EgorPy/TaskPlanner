from datetime import datetime
from typing import List, Optional
from models import Task
from storage import TaskStorage
from logger import Logger
from activity import ActivityTracker

DEFAULT_PRIORITY = 1


class TaskPlanner:
    def __init__(self, storage: TaskStorage, logger: Logger, tracker: ActivityTracker):
        self.storage = storage
        self.logger = logger
        self.tracker = tracker
        self.tasks: List[Task] = self.storage.load()

    def _next_id(self) -> int:
        return max((t.id for t in self.tasks), default=0) + 1

    def _max_priority(self) -> int:
        return max((t.priority for t in self.tasks), default=DEFAULT_PRIORITY)

    def add_task(self, text: str, priority: Optional[str], deadline: Optional[str]):
        if priority == "max":
            p = self._max_priority() + 1
        elif priority is None:
            p = DEFAULT_PRIORITY
        else:
            p = int(priority)

        task = Task(
            id=self._next_id(),
            created_at=datetime.now().isoformat(timespec="seconds"),
            text=text,
            priority=p,
            deadline=deadline
        )

        self.tasks.append(task)
        self.storage.save(self.tasks)

        self.logger.log(f"add: {task.id}")
        self.tracker.record("task_created", task.id)

    def mark_task_done(self, task_id: int):
        for t in self.tasks:
            if t.id == task_id:
                t.done_at = datetime.now().isoformat(timespec="seconds")
                break

        self.storage.save(self.tasks)
        self.logger.log(f"done: {task_id}")
        self.tracker.record("task_completed", task_id)

    def remove_task(self, task_id: int):
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self.storage.save(self.tasks)

        self.logger.log(f"remove: {task_id}")
        self.tracker.record("task_removed", task_id)

    def active_tasks(self) -> List[Task]:
        return sorted(
            (t for t in self.tasks if t.done_at is None),
            key=lambda t: (-t.priority, t.deadline or "9999-12-31", t.created_at)
        )
