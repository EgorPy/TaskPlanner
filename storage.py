import json
from pathlib import Path
from typing import List
from models import Task


class TaskStorage:
    def __init__(self, path: str):
        self.path = Path(path)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def load(self) -> List[Task]:
        return [Task(**t) for t in json.loads(self.path.read_text(encoding="utf-8"))]

    def save(self, tasks: List[Task]):
        self.path.write_text(
            json.dumps([t.__dict__ for t in tasks], indent=2),
            encoding="utf-8"
        )
