tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Task")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task Added")

    elif choice == "2":
        print("\nYour Tasks:")

        for task in tasks:
            print(task)

    elif choice == "3":
        print("Thank You")
        break

    else:
        print("Wrong choice")