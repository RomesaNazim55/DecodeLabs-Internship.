def display_tasks(tasks):
    """Display all tasks currently stored in the to-do list."""
    if not tasks:
        print("\nNo tasks have been added yet.")
        return

    print("\n========== TO-DO LIST ==========")

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

    print("================================")


def main():
    """Run the To-Do List application."""
    tasks = []

    print("================================")
    print("        TO-DO LIST APP")
    print("================================")

    while True:
        task = input("\nEnter a task (or type 'done' to finish): ").strip()

        if task.lower() == "done":
            break

        if task:
            tasks.append(task)
            print(f"Task added successfully: {task}")
        else:
            print("Task cannot be empty.")

    display_tasks(tasks)

    print("\nProgram completed successfully.")


if __name__ == "__main__":
    main()