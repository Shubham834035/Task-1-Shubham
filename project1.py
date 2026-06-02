task_database = []

def main():
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            task_description = input("Enter the task: ")
            task_row = {
                "id": len(task_database) + 1,
                "task": task_description
            }
            task_database.append(task_row)
            print("Task added successfully.")

        elif choice == '2':
            if not task_database:
                print("The database is currently empty.")
            else:
                print("\n--- Current Task List ---")
                for item in task_database:
                    print(f"ID: {item['id']} | Task: {item['task']}")

        elif choice == '3':
            break
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main()