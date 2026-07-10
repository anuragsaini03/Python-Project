#To-do app

import json
from datetime import datetime

class Task:
    def __init__(self, title, description, due_date):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = "to-do"

    def update_status(self, new_status):
        self.status = new_status

    def __str__(self):
        return f"{self.title} - {self.status} - {self.due_date}"

    def to_dict(self):
        return{
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "status": self.status
        }



class ToDoList:
    def _init_(self):
        self.tasks = []

    def add_task(self, title, description, due_date):
        new_task = Task(title, description, due_date)
        self.tasks.append(new_task)
        print(f"Task '{title}' added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("\nYour to-do list is empty!")
            return
        
        print("\n--- Current Tasks ---")
        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. {task}")
        print("---------------------")

    def change_task_status(self, index, new_status):
        try:
            task = self.tasks[index - 1]
            task.update_status(new_status)
            print(f"Updated '{task.title}' status to '{new_status}'.")
        except IndexError:
            print("Invalid task number.")

    def delete_task(self, index):
        try:
            removed = self.tasks.pop(index - 1)
            print(f"Deleted task: '{removed.title}'")
        except IndexError:
            print("Invalid task number.")


# --- Interactive Menu Loop ---
def main():
    todo = ToDoList()

    while True:
        print("\n===== TO-DO APP =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task Status")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            todo.view_tasks()
        
        elif choice == "2":
            title = input("Enter task title: ")
            description = input("Enter description: ")
            due_date = input("Enter due date (e.g., YYYY-MM-DD): ")
            todo.add_task(title, description, due_date)
            
        elif choice == "3":
            todo.view_tasks()
            if todo.tasks:
                try:
                    idx = int(input("Enter the task number to update: "))
                    print("Available statuses: to-do, in-progress, completed")
                    status = input("Enter new status: ").strip().lower()
                    todo.change_task_status(idx, status)
                except ValueError:
                    print("Please enter a valid number.")
                    
        elif choice == "4":
            todo.view_tasks()
            if todo.tasks:
                try:
                    idx = int(input("Enter the task number to delete: "))
                    todo.delete_task(idx)
                except ValueError:
                    print("Please enter a valid number.")
                    
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please select 1-5.")

if __name__ == "__main__":
    main()

