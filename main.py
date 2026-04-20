# =============================================================
# PYTHON PROJECT: Advanced Task Manager (CLI Application)
# =============================================================
# This is a COMPLETE beginner-to-intermediate level Python project
# suitable for:
# - GitHub portfolio
# - Internship applications
# - Resume projects
# - Learning real-world Python structure
#
# FEATURES INCLUDED:
# ------------------
# 1. Add Task
# 2. View Tasks
# 3. Update Task
# 4. Delete Task
# 5. Mark Task as Completed
# 6. Search Task
# 7. Persistent Storage using JSON
# 8. Input Validation
# 9. Logging System
# 10. Error Handling
# 11. Clean Modular Code
#
# =============================================================
# PROJECT FOLDER STRUCTURE (Create manually in VS Code)
# =============================================================
# task_manager_project/
# |
# |-- main.py
# |-- tasks.json
# |-- requirements.txt
# |-- .gitignore
# |-- README.md
#
# =============================================================
# requirements.txt
# =============================================================
# (No external libraries required)
#
# =============================================================
# .gitignore
# =============================================================
# __pycache__/
# *.pyc
# tasks.json
#
# =============================================================
# README.md (Copy this into README file)
# =============================================================
# # Task Manager CLI Project
#
# Features:
# - Add, update, delete tasks
# - Search tasks
# - Mark tasks completed
# - JSON data storage
# - Logging
#
# Run:
# python main.py
#
# =============================================================
# GITHUB PUSH STEPS (FROM VS CODE TERMINAL)
# =============================================================
# git init
# git add .
# git commit -m "Initial commit"
# git branch -M main
# git remote add origin https://github.com/YOUR_USERNAME/task-manager.git
# git push -u origin main
# =============================================================

import json
import os
import logging
from datetime import datetime

# =============================================================
# LOGGING CONFIGURATION
# =============================================================

logging.basicConfig(
    filename="task_manager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# =============================================================
# FILE SETUP
# =============================================================

FILE_NAME = "tasks.json"


def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)


# =============================================================
# LOAD TASKS
# =============================================================

def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except Exception as e:
        logging.error(f"Error loading tasks: {e}")
        return []


# =============================================================
# SAVE TASKS
# =============================================================

def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)
    except Exception as e:
        logging.error(f"Error saving tasks: {e}")


# =============================================================
# GENERATE TASK ID
# =============================================================

def generate_task_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


# =============================================================
# ADD TASK
# =============================================================

def add_task():
    tasks = load_tasks()

    title = input("Enter task title: ")

    if not title.strip():
        print("Task title cannot be empty!")
        return

    task = {
        "id": generate_task_id(tasks),
        "title": title,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    tasks.append(task)
    save_tasks(tasks)

    logging.info("Task added")

    print("Task added successfully!")


# =============================================================
# VIEW TASKS
# =============================================================

def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\nTask List")
    print("-" * 40)

    for task in tasks:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Status: {task['status']}")
        print(f"Created: {task['created_at']}")
        print("-" * 40)


# =============================================================
# UPDATE TASK
# =============================================================

def update_task():
    tasks = load_tasks()

    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Invalid ID")
        return

    for task in tasks:
        if task["id"] == task_id:
            new_title = input("Enter new title: ")

            if not new_title.strip():
                print("Title cannot be empty")
                return

            task["title"] = new_title
            save_tasks(tasks)

            logging.info("Task updated")

            print("Task updated successfully!")
            return

    print("Task not found.")


# =============================================================
# DELETE TASK
# =============================================================

def delete_task():
    tasks = load_tasks()

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid ID")
        return

    new_tasks = [task for task in tasks if task["id"] != task_id]

    if len(new_tasks) == len(tasks):
        print("Task not found.")
        return

    save_tasks(new_tasks)

    logging.info("Task deleted")

    print("Task deleted successfully!")


# =============================================================
# MARK TASK COMPLETE
# =============================================================

def complete_task():
    tasks = load_tasks()

    try:
        task_id = int(input("Enter task ID to mark complete: "))
    except ValueError:
        print("Invalid ID")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_tasks(tasks)

            logging.info("Task completed")

            print("Task marked as completed!")
            return

    print("Task not found.")


# =============================================================
# SEARCH TASK
# =============================================================

def search_task():
    tasks = load_tasks()

    keyword = input("Enter keyword to search: ").lower()

    results = [task for task in tasks if keyword in task["title"].lower()]

    if not results:
        print("No matching tasks found.")
        return

    print("\nSearch Results")
    print("-" * 40)

    for task in results:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Status: {task['status']}")
        print("-" * 40)


# =============================================================
# MENU
# =============================================================

def menu():
    while True:
        print("\n==== TASK MANAGER ====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Complete Task")
        print("6. Search Task")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            complete_task()
        elif choice == "6":
            search_task()
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice")


# =============================================================
# MAIN
# =============================================================

if __name__ == "__main__":
    initialize_file()
    menu()
