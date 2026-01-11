import json
from pathlib import Path
from datetime import datetime


class ActivityTracker:
    def __init__(self, path: str = "activity.json"):
        self.path = Path(path)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def record(self, event: str, task_id: int):
        data = json.loads(self.path.read_text(encoding="utf-8"))
        data.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "event": event,
            "task_id": task_id
        })
        self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")
