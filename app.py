# A simple command-line interface (CLI) application for managing tasks.

def display_menu():
    """Displays the main menu options to the user."""
    print("Please select an option:")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Delete a task")
    print("4. Quit")



def add_task(tasks):
    """Adds a new task to the tasks list."""
    task = input("Enter the task you want to add: ")
    tasks.append(task)



def view_tasks(tasks):
    """Displays the current tasks in the tasks list."""
    if not tasks:
        print("No tasks to view.")
    else:
        print("Current tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")



def delete_task(tasks):
    """Deletes a task from the tasks list based on user input."""
    if not tasks:
        print("No tasks to delete.")
    else:
        view_tasks(tasks)
        try:
            task_number = int(input("Enter the number of the task you want to delete: "))
            if 1 <= task_number <= len(tasks):
                deleted_task = tasks.pop(task_number - 1)
                print(f"Deleted task: {deleted_task}")
            else:
                print("Invalid task number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")



def main():
    """Main function to run the CLI application."""
    tasks = []
    print("Welcome to the task manager!")
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            delete_task(tasks)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select a valid option from the menu.")
if __name__ == "__main__":    main()


    