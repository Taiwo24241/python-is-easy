def to_do_list():
    tasks = []

    while True:
        print("What will you like to do? ")
        choice = input("1. Add task 2. Remove task 3. Show task 4. Quit: ")
        if choice == "1":
            task = input("enter task: ")
            tasks.append(task)
        elif choice == "2":
            task = input("Enter the task you want to remove: ")
            if task in tasks:
                tasks.remove(task)
            else:
                print("Task not found")
        elif choice == "3":
            print("Task: ")
            for task in tasks:
                print(f"_{task}")
        elif choice == "4":
            return
        else:
            print("Invalid input")
to_do_list()