from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    id: int
    created_at: str
    text: str
    priority: int
    deadline: Optional[str]
    done_at: Optional[str] = None
