import os

TODO_FILE = "todo.txt"

def load_tasks():
    """Load tasks from the todo file."""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            tasks = [line.strip() for line in f.readlines()]
        return tasks
    return []

def save_tasks(tasks):
    """Save tasks to the todo file."""
    with open(TODO_FILE, "w") as f:
        for task in tasks:
            f.write(f"{task}\n")

def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("No tasks found.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    print("-" * 20)

def add_task(tasks):
    """Prompt the user for a task and add it to the list."""
    task = input("Enter a new task: ")
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print(f"Task '{task}' added.")
    else:
        print("Task cannot be empty.")

def delete_task(tasks):
    """Delete a task by its number."""
    view_tasks(tasks)
    if tasks:
        try:
            task_num = int(input("Enter the number of the task to delete: "))
            if 1 <= task_num <= len(tasks):
                removed_task = tasks.pop(task_num - 1)
                save_tasks(tasks)
                print(f"Task '{removed_task}' deleted.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    """Main application loop."""
    tasks = load_tasks()
    while True:
        print("\nMenu:")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Delete a task")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
