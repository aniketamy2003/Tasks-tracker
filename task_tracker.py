tasks = []

print("Welcome to Task Tracker!")
print("Commands: add, view, complete, exit")

while True:
    command = input("\nEnter command: ").strip().lower()

    if command == "add":
        task = input("Enter task description: ").strip()
        if task:
            tasks.append(task)
            print(f"Task added: {task}")
        else:
            print("Task description cannot be empty.")

    elif command == "view":
        if not tasks:
            print("No tasks yet.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, 1):
                print(f"  {i}. {task}")

    elif command == "complete":
        if not tasks:
            print("No tasks to complete.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, 1):
                print(f"  {i}. {task}")
            try:
                index = int(input("Enter task number to complete: "))
                if 1 <= index <= len(tasks):
                    completed = tasks[index - 1]
                    tasks[index - 1] = f"completed {completed}"
                    print(f"Marked as complete: {completed}")
                else:
                    print(f"Invalid index. Please enter a number between 1 and {len(tasks)}.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    elif command == "exit":
        print("Goodbye!")
        break

    else:
        print("Unknown command. Use: add, view, complete, exit")
