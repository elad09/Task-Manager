import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task():
    title = input("Enter task title: ")
    description = input("Enter task description: ")

    task = {
        "id": int(datetime.now().timestamp()),
        "title": title,
        "description": description,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "completed": False,
    }

    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print("\nTask added successfully!\n")


def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("\nNo tasks found.\n")
        return

    print("\nYour Tasks:")
    print("----------------------------------")
    for task in tasks:
        status = "✔ Completed" if task["completed"] else "✗ Pending"
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Created: {task['created_at']}")
        print(f"Status: {status}")
        print("----------------------------------")


def mark_completed():
    task_id = input("Enter task ID to mark as completed: ")

    tasks = load_tasks()
    for task in tasks:
        if str(task["id"]) == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("\nTask marked as completed!\n")
            return

    print("\nTask ID not found.\n")


def delete_task():
    task_id = input("Enter task ID to delete: ")

    tasks = load_tasks()
    new_tasks = [task for task in tasks if str(task["id"]) != task_id]

    if len(new_tasks) == len(tasks):
        print("\nTask ID not found.\n")
        return

    save_tasks(new_tasks)
    print("\nTask deleted successfully!\n")


def main():
    while True:
        print("\nTask Manager")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid option, try again.\n")


if __name__ == "__main__":
    main()
