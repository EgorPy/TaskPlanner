from ved3v_ascii_art import art
from app import App


class TaskPlanner(App):
    def __init__(self, name: str = "TaskPlanner"):
        super().__init__(name)

        self.options = {
            "1": self.show_tasks,
            "2": self.add_task,
            "3": self.mark_task_done,
            "4": self.remove_task,
        }

        self.tasks = []

    def show_tasks(self):
        """ Shows tasks """

        if not self.tasks:
            print("No tasks\n")

        for task in self.tasks:
            print(task)

    def add_task(self):
        raise NotImplementedError

    def remove_task(self):
        raise NotImplementedError

    def mark_task_done(self):
        raise NotImplementedError

    def execute_selected_option(self, option: str):
        if option not in self.options:
            return "Invalid option\n"
        self.options[option]()

    def show_name(self):
        print("Welcome back!\n\n")
        print(art)

    def run(self):
        """ Run the app """

        self.show_name()

        try:
            while True:
                print("Choose option:")
                print("1. Show tasks")
                print("2. Add task")
                print("3. Mark task done")
                print("4. Remove task")
                self.execute_selected_option(input())
        except KeyboardInterrupt:
            pass
