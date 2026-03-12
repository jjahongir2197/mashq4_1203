# 3) Task Manager

class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def complete(self):
        self.done = True

    def info(self):
        status = "Done" if self.done else "Pending"
        return f"{self.title} | {status}"


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(Task(title))

    def show_tasks(self):
        for i, t in enumerate(self.tasks):
            print(i+1, t.info())

    def complete_task(self, index):
        self.tasks[index].complete()


def run():
    tm = TaskManager()

    while True:
        print("\n1 Add Task")
        print("2 Show Tasks")
        print("3 Complete Task")
        print("4 Exit")

        c = input()

        if c == "1":
            tm.add_task(input("Task: "))

        elif c == "2":
            tm.show_tasks()

        elif c == "3":
            tm.show_tasks()
            i = int(input("Task: ")) - 1
            tm.complete_task(i)

        else:
            break


run()
