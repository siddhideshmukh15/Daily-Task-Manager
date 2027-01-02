from datetime import date, datetime

tasks = []

while True:
    print("\n===== DAILY TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Update Task")
    print("6. Search Task")
    print("7. View Pending Tasks")
    print("8. View Completed Tasks")
    print("9. Task Progress")
    print("10. Task Priority")
    print("11. Task Category")
    print("12. View Today's Tasks")
    print("13. Sort Tasks")
    print("14. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter task: ")
        priority = input("Enter priority (High/Medium/Low): ").capitalize()
        category = input("Enter category: ")

        deadline = input("Enter deadline (YYYY-MM-DD): ")

        if priority not in ["High", "Medium", "Low"]:
            print("Invalid priority!")
        else:
            try:
                datetime.strptime(deadline, "%Y-%m-%d")

                tasks.append({
                    "name": name,
                    "status": "Pending",
                    "priority": priority,
                    "category": category,
                    "deadline": deadline
                })

                print("Task added successfully!")

            except ValueError:
                print("Invalid date format!")

    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, 1):
                print("\n", i, task["name"])
                print("Status:", task["status"])
                print("Priority:", task["priority"])
                print("Category:", task["category"])
                print("Deadline:", task["deadline"])

    elif choice == "3":
        for i, task in enumerate(tasks, 1):
            print(i, task["name"])

        try:
            num = int(input("Enter task number: "))
            if 1 <= num <= len(tasks):
                tasks[num-1]["status"] = "Completed"
                print("Task completed!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "4":
        for i, task in enumerate(tasks, 1):
            print(i, task["name"])

        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                tasks.pop(num-1)
                print("Task deleted!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "5":
        for i, task in enumerate(tasks, 1):
            print(i, task["name"])

        try:
            num = int(input("Enter task number to update: "))
            if 1 <= num <= len(tasks):
                tasks[num-1]["name"] = input("Enter new task: ")
                print("Task updated!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "6":
        search = input("Enter task name: ").lower()
        found = False

        for task in tasks:
            if search in task["name"].lower():
                print(task["name"], "-", task["status"])
                found = True

        if not found:
            print("Task not found.")

    elif choice == "7":
        for task in tasks:
            if task["status"] == "Pending":
                print(task["name"], "-", task["deadline"])

    elif choice == "8":
        for task in tasks:
            if task["status"] == "Completed":
                print(task["name"])

    elif choice == "9":
        completed = sum(1 for t in tasks if t["status"] == "Completed")
        pending = len(tasks) - completed

        print("Total Tasks:", len(tasks))
        print("Completed:", completed)
        print("Pending:", pending)

    elif choice == "10":
        for task in tasks:
            print(task["name"], "-", task["priority"])

    elif choice == "11":
        category = input("Enter category: ").lower()
        found = False

        for task in tasks:
            if task["category"].lower() == category:
                print(task["name"], "-", task["status"])
                found = True

        if not found:
            print("No tasks in this category.")

    elif choice == "12":
        today = date.today().isoformat()
        found = False

        for task in tasks:
            if task["deadline"] == today:
                print(task["name"], "-", task["status"])
                found = True

        if not found:
            print("No tasks due today.")

    elif choice == "13":
        order = {"High": 1, "Medium": 2, "Low": 3}
        sorted_tasks = sorted(
            tasks,
            key=lambda t: order[t["priority"]]
        )

        for task in sorted_tasks:
            print(task["name"], "-", task["priority"])

    elif choice == "14":
        print("Thank you for using Daily Task Manager!")
        break

    else:
        print("Invalid choice!")