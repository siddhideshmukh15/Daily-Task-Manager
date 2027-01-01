print("==== DAILY TASK MANAGER ====")
from datetime import date,datetime
tasks=[]
while True:
    print("1. Add Task")
    print("2.View Task")
    print("3.Complete Task")
    print("4.Delete Task")
    print("5.Search Task")
    print("6.update Task")
    print("7.view pending Task")
    print("8.view completed Task")
    print("9.view progress")
    print("10.Task priority")
    print("11.Task category")
    print("12.view Today's Tasks")
    print("13. Exit")

    choice=input("Enter your choice:")

    if choice=="1":
        name=input("Enter your task:")
        priority=input("Enter priority(High/Medium/low):")
        category=input("Enter category:")
        deadline=input("Enter deadline(yy-mm-dd):")
        
        
        tasks.append({
            "name":name,
            "status":"pending",
            "priority":priority,
            "category":category,
            "deadline":deadline

        })

    elif choice=="2":
        if not tasks:
            print("No tasks found!")
        else:
            print("\n=== YOUR TASkS===")
            for i,task in enumerate(tasks,1):
                print(i,task["name"],"-",task["status"])
    elif choice=="3":
        if not tasks:
            print("No task found!")
            continue
        for i,task in enumerate(tasks,1):
            print(i,task["name"],"-",task["status"])
        try:
            number=int(input("Enter task number to complete:"))

            if 1<= number >=len(tasks):
                tasks[number-1]["status"]="completed"
                print("Task completed successfully!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Please enter a valid nmber!")

    elif choice=="4":
        if not tasks:
            print("No tasks available!")

            continue
        for i,task in enumerate(tasks,1):
            print(i,task["name"],"-",task["status"])
            try:
                number=int(input("Enter task number to delete:"))
                if  1 <= number <= len(tasks):
                    deleted=tasks.pop(number-1)
                    print(deleted["name"],"deeted successfully!")
                else:
                    print("Invalid task number!")

            except ValueError:
                print("please enter a valid number!")

    elif choice=="5":
        search=input("Enter task name to search:").lower()
        found=False

        for task in tasks:
            if search in task["name"].lower():
                print("Task found:",task["name"])
                found=True

            if  found == False:
                print("Task not found!")

    elif choice=="6":
        if len(tasks)==0:
            print("No tasks to update")
        else:
            for i,task in enumerate(tasks,1):
                print(i,"-",task["name"])
                try:
                    num=int(input("Enter task number to update:"))

                    if 1<=num<=len(tasks):
                        new_task=input("Enter new task name:")
                        tasks[number-1]["name"]=new_task
                        print("Task updated successfuly!")
                    else:
                        print("Invalid task number")
                except ValueError:
                    print("Enter a valid number.")

    elif choice=="7":
        print("\n--- Pending Tasks ---")
        found=False
        for task in tasks:
            if task["status"]=="pending":
                print(task["name"])
                found=True

        if not found:
            print("No pending tasks")
    elif choice=="8":
        print("\n---- Completed Task ----")
        found=False
        for task in tasks:
            if task["status"]=="Completed":
                print(task["name"])
                found=True
            if not found:
                print("No completed tasks.")

    elif choice=="9":
        completed=0
        pending=0

        for task in tasks:
            if task["status"]=="Completed":
                completed+=1
            else:
                pending+=1

        print("\n---- Task progress----")
        print("Total tasks:",len(tasks))
        print("Completed Tasks:",completed)
        print("pending Tasks:",pending)

    elif choice=="10":
        for task in tasks:
            print(task["name"],"-",task["priority"])

    elif choice=="11":
        category=input("Enter category:").lower()
        found=False

        for task in tasks:
            if task["category"].lower()==category:
                print(task["name"],"-",task["status"])
                found=True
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
            


    elif choice=="13":
        print("Thank you for using Daily Task Manager!")
        break
    else:
        print("Invalid choice! Try again")


