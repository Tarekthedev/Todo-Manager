# Todo Manager 
# © 2026 Tarekthedev

task_dict = {}

def add_task(task:str,task_dict:dict):
    if not task.strip():
        print("Task cannot be empty.")
    elif task.strip() in task_dict:
        print("Task exists already")
    else:
        task = task.strip()
        task_dict[task] = False
        print(f"Task '{task}' added.")

def delete_task(task, task_dict):
    try:
        tasknumber = int(task)
        if 0 < tasknumber <= len(task_dict): #bigger than 0 and smaller than the length of the task list
            task = list(task_dict.keys())[tasknumber - 1] #make a list of the keys and get the task at the index of tasknumber - 1
            del task_dict[task]                   #delete the task from the task list
        else:
            print("Invalid task number.")
            return
    except ValueError:
        if task in task_dict:
            del task_dict[task]
        else:
            print("Task not found.")
            return 

    print(f"Task '{task}' deleted.")
    print("Updated task list: " + show_tasks(task_dict))


def show_tasks(task_dict):
    if not task_dict:
        return ("No tasks available.")
    else:
        result = "\n"
        for i, (task, done) in enumerate(task_dict.items(), start=1):
            status = "Done" if done else "Not Done"
            result += f"{i}. {task} - {status}\n"
        return result

def mark_task_as_done(task, task_dict:dict):
    try:
        if task in task_dict and task_dict[task] is False: 
            task_dict[task] = True
            print(f"Task '{task}' marked as done.")
        elif task.isdigit():
            task=int(task)
            task_list=list(task_dict.keys())
            if 0 < task <= len(task_list):
                task = task_list[task-1]
                if task_dict[task] is False :
                    task_dict[task] = True
                    print(f"Task '{task}' marked as done.")
                else:
                    print("Task is already done")
            else:
                print("Invalid task number.")
        elif task in task_dict and task_dict[task] is True:
            print("Task is already done")
        else:
            print("Task doesn't excists.")
    except KeyError:
        print("Task not found.")

def handle_command(prompt,task_dict):
    if prompt == 1:
        task = input("Enter your task: ")
        add_task(task, task_dict)

    elif prompt == 2:
        number = input("Enter the number or the name of the task to mark as done: ")
        mark_task_as_done(number, task_dict)

    elif prompt == 3:
        name = (input("Enter the number or the name of the task to delete: "))
        delete_task(name, task_dict)

    elif prompt == 4:
        print("Your tasks: " + show_tasks(task_dict))

    elif prompt == 5:
        save_tasks(task_dict)
        print("Bye!")
        exit()
    else:
        print("Type a number from 1 to 5.")

def save_tasks(task_dict):
    pass #Coming soon

def main():

    print("Welcome to To-Do Manager!")
    print("""Type a Number:
    1 Create new Todo.
    2 Mark Todo as done
    3 Delete Todo
    4 Show Todo List
    5 Exit """)
    while True:
        prompt=input()
        try:
            prompt=int(prompt)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        handle_command(prompt,task_dict)

if __name__ == "__main__":
    main()