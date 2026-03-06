import json
import os

#  The file where we save tasks
FILE_NAME = "tasks.json"


# LOAD tasks from file
def load_tasks():
    """Read tasks from the JSON file. If file doesn't exist, return empty list."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


#  SAVE tasks to file
def save_tasks(tasks):
    """Write all tasks into the JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


#  ADD a new task
def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print(" Task title cannot be empty!\n")
        return

    # Priority
    print("Priority: 1 = High  |  2 = Medium  |  3 = Low")
    priority_choice = input("Choose priority (1/2/3): ").strip()
    priority_map = {"1": "High", "2": "Medium", "3": "Low"}
    priority = priority_map.get(priority_choice, "Medium")  # default = Medium

    # Due date
    due_date = input("Due date (e.g. 2025-12-31) or press Enter to skip: ").strip()
    if not due_date:
        due_date = "No due date"

    # Build the task object (a dictionary)
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "completed": False,
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f" Task '{title}' added!\n")


#  VIEW all tasks
def view_tasks(tasks):
    if not tasks:
        print(" No tasks yet! Add one first.\n")
        return

    print("\n" + "=" * 50)
    print(f"{'ID':<5} {'Title':<20} {'Priority':<10} {'Due Date':<15} {'Status'}")
    print("=" * 50)

    for task in tasks:
        status = " Done" if task["completed"] else "⏳ Pending"
        print(
            f"{task['id']:<5} {task['title']:<20} {task['priority']:<10} {task['due_date']:<15} {status}"
        )

    print("=" * 50 + "\n")


#  MARK task as completed
def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter task ID to mark as completed: "))
    except ValueError:
        print(" Please enter a valid number!\n")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print(f"ℹ  Task '{task['title']}' is already completed!\n")
            else:
                task["completed"] = True
                save_tasks(tasks)
                print(f" Task '{task['title']}' marked as completed!\n")
            return

    print(" Task ID not found!\n")


#  DELETE a task
def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print(" Please enter a valid number!\n")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            # Re-number IDs so they stay clean
            for i, t in enumerate(tasks):
                t["id"] = i + 1
            save_tasks(tasks)
            print(f"  Task deleted!\n")
            return

    print(" Task ID not found!\n")


#  MAIN MENU
def main():
    print("=" * 40)
    print("   📝  CLI To-Do List App")
    print("=" * 40)

    tasks = load_tasks()  # Load saved tasks when app starts

    while True:
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print(" Bye!See Ya !")
            break
        else:
            print(" Invalid choice! Pick 1 to 5.\n")


# Run the app
if __name__ == "__main__":
    main()
