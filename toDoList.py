    # To-Do List Application
class TodoList:
    def __init__(self):
        self.tasks = []
     
    def add_task(self, task):
        self.tasks.append(task)
        print(f"Task '{task}' added.")
     
    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
            print(f"Task '{task}' removed.")
        else:
            print(f"Task '{task}' not found.")
     
    def view_tasks(self):
        if not self.tasks:
            print("No tasks to show.")
        else:
            print("To-Do List:")
            for task in self.tasks:
                print(f"- {task}")
     
    # Create a to-do list
todo = TodoList()
 
# Add, remove, or view tasks
todo.add_task("Finish Python project")
todo.add_task("Go for a walk")
todo.view_tasks()
todo.remove_task("Go for a walk")
todo.view_tasks()