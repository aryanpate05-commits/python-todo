import json
import os

FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")


def pick_task(tasks):
    show_tasks(tasks)
    choice = input("Task number: ")
    if choice.isdecimal() and 1 <= int(choice) <= len(tasks):
        return int(choice) - 1
    print("Invalid number.")
    return None


def main():
    tasks = load_tasks()
    while True:
        print("\n1. Add  2. View  3. Complete  4. Delete  5. Exit")
        choice = input("Choose: ")
        if choice == "1":
            title = input("Task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice in ("3", "4"):
            index = pick_task(tasks)
            if index is not None:
                if choice == "3":
                    tasks[index]["done"] = True
                else:
                    tasks.pop(index)
                save_tasks(tasks)
        elif choice == "5":
            break
        else:
            print("Choose 1 to 5.")


if __name__ == "__main__":
    main()
