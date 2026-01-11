from dataclasses import dataclass


@dataclass
class ActivityEvent:
    timestamp: str
    event_type: str
    task_id: int
