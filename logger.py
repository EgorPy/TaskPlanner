from datetime import datetime


class Logger:
    def __init__(self, path: str = "taskplanner.log"):
        self.path = path

    def log(self, text: str):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] {text}\n")
