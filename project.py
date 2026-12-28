
# Offline Study Planner

import json
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("study_tasks.json")


def clean_title(title):
    title = " ".join(title.split())

    if not title:
        raise ValueError("Title cannot be empty.")

    return title


def parse_due(value):
    value = value.strip()

    if not value:
        return None

    try:
        parsed = date.fromisoformat(value)

        if parsed.isoformat() != value:
            raise ValueError

        return parsed.isoformat()

    except ValueError:
        raise ValueError("Use a valid date in YYYY-MM-DD format.")


def make_task(title, due=""):
    return {
        "title": clean_title(title),
        "due": parse_due(due),
        "done": False
    }


def task_status(task, today=None):
    if task["done"]:
        return "done"

    today = today or date.today()

    if task["due"] and date.fromisoformat(task["due"]) < today:
        return "overdue"

    return "open"


def load_tasks():
    if not DATA_FILE.exists():
        return []

    tasks = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    if not isinstance(tasks, list):
        raise ValueError("Invalid task file format.")

    for task in tasks:
        if (
            not isinstance(task, dict)
            or not isinstance(task.get("title"), str)
            or not isinstance(task.get("done"), bool)
            or "due" not in task
            or (
                task["due"] is not None
                and not isinstance(task["due"], str)
            )
        ):
            raise ValueError("Invalid task data.")

        clean_title(task["title"])

        if task["due"] is not None:
            if not parse_due(task["due"]):
                raise ValueError("Invalid saved due date.")

    return tasks


def save_tasks(tasks):
    temp_file = DATA_FILE.with_suffix(".tmp")

    temp_file.write_text(
        json.dumps(tasks, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    temp_file.replace(DATA_FILE)


def main():
    try:
        tasks = load_tasks()

    except (OSError, ValueError) as exc:
        print(f"Could not load tasks: {exc}")
        return

    print("\n=== OFFLINE STUDY PLANNER ===")

    while True:
        print("\n1. List tasks")
        print("2. Add task")
        print("3. Mark done")
        print("4. Delete task")
        print("5. Quit")

        choice = input("\nChoose: ").strip()

        if choice == "1":
            if not tasks:
                print("\nNo tasks yet.")
                continue

            print("\n--- YOUR TASKS ---")

            for i, task in enumerate(tasks, 1):
                due = task["due"] or "No due date"
                status = task_status(task).upper()

                print(
                    f'{i}. {task["title"]} '
                    f'({due}) - {status}'
                )

        elif choice == "2":
            try:
                title = input("Title: ")
                due = input("Due date (YYYY-MM-DD, optional): ")

                task = make_task(title, due)

                updated_tasks = tasks + [task]
                save_tasks(updated_tasks)
                tasks = updated_tasks

                print("Task added successfully.")

            except ValueError as exc:
                print(f"Invalid task: {exc}")

            except OSError as exc:
                print(f"Could not save task: {exc}")

        elif choice in ("3", "4"):
            if not tasks:
                print("No tasks available.")
                continue

            try:
                index = int(input("Task number: ")) - 1

                if not 0 <= index < len(tasks):
                    raise ValueError("No such task.")

                updated_tasks = [task.copy() for task in tasks]

                if choice == "3":
                    updated_tasks[index]["done"] = True
                    message = "Task marked as done."

                else:
                    updated_tasks.pop(index)
                    message = "Task deleted successfully."

                save_tasks(updated_tasks)
                tasks = updated_tasks

                print(message)

            except ValueError as exc:
                print(f"Invalid selection: {exc}")

            except OSError as exc:
                print(f"Could not save changes: {exc}")

        elif choice == "5":
            print("\nGoodbye. Keep studying!")
            break

        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nPlanner closed.")
