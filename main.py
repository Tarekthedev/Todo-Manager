# Todo Manager 
# © 2026 Tarekthedev

import json 
import datetime


def add_task(task:list,task_dict:dict):
    if len(task) < 2:
        print("Please specify a task.")
        return
    task=task[1].strip()
    if task in task_dict:
        print("Task exists already")
    else:
        task_dict[task] = {"done": False, "priority": "medium", "created_at": get_time()} #TODO use created_at to store the time the task was created
        print(f"Task '{task}' added.")


def delete_task(task, task_dict: dict):
    if len(task) < 2:
        print("Please specify a task.")
        return
    try:
        task = task[1].strip()
        tasknumber = int(task)
        if 0 < tasknumber <= len(task_dict): #bigger than 0 and smaller than the length of the task list
            task_name = list(task_dict.keys())[tasknumber - 1] #make a list of the keys and get the task at the index of tasknumber - 1
            del task_dict[task_name]                   #delete the task from the task list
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
    print("Updated task list:  " + show_tasks(task_dict))


def show_tasks(task_dict):
    if not task_dict:
        return ("No tasks available.")
    else:
        result = "\n"
        for i, (task, details) in enumerate(task_dict.items(), start=1):
            status = "Done" if details["done"] is True else "Not Done"
            result += f"{i}. {task} - {status} - {details['priority']}\n"
        return result

def mark_task_as_done(task, task_dict:dict):
    if len(task) < 2:
        print("Please specify a task.")
        return

    task = task[1].strip()

    if not task:
        print("Task cannot be empty.")
        return
    
    if task.isdigit():  # Check if task is a number
        tasknumber = int(task)
        if not 0 < tasknumber <= len(task_dict):
            print("Invalid task number.")
            return
        task = list(task_dict.keys())[tasknumber - 1]

    if task not in task_dict:
        print("Task doesn't exist.")
        return
    
    if task_dict[task]["done"]:
        print("Task is already done.")
        return
    
    task_dict[task]["done"] = True
    print(f"Task '{task}' marked as done.")

def change_priority(task, task_dict:dict, new_priority:str):
    task = task.strip()
    if new_priority not in ["low", "medium", "high"]:
        print("Invalid priority. Please choose from 'low', 'medium', or 'high'.")
        return
    if task in task_dict:
        try:
            task_dict[task]["priority"] = new_priority
            print(f"Priority for task '{task}' changed to {new_priority}.")
        except IndexError: 
            print("False Formatting. Please use the format: /priority <task> <low/medium/high>")
    else:
        print("Task not found.")

def save_tasks(task_dict):
    with open("tasks.json", encoding="UTF-8", mode="w") as tasks_file:
        json.dump(task_dict, tasks_file, indent=4)

def load_tasks():
    try:
        with open("tasks.json", encoding="UTF-8", mode="r") as tasks_file:
            return json.load(tasks_file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("Error: tasks.json is not a valid JSON file.")
        return {}

def get_time():
    now = datetime.datetime.now()
    return now.strftime("%Y-%m-%d %H:%M")

def handle_commands(prompt,task_dict): #for CLI commands
    prompt = prompt.strip()
    prompt = prompt.split(" ", maxsplit=1) #split the command into command and task
    command=prompt[0].lower()

    if command == "/add" or command == "/create":
        add_task(prompt,task_dict)

    elif command == "/delete" or command == "/del":
        delete_task(prompt, task_dict)

    elif command == "/done":
        mark_task_as_done(prompt, task_dict)

    elif command == "/show" or command == "/list":
        print("Your tasks: " + show_tasks(task_dict))

    elif command == "/save":
        save_tasks(task_dict)
        print("Tasks saved.")

    elif command == "/exit":
        save_tasks(task_dict)
        print("Tasks saved. Exiting the program.")
        exit()

    elif command == "/reset" or command == "/clear":
        task_dict.clear()
        print("All tasks have been cleared.")

    elif command == "/time":
        print("Current time: " + get_time())

    elif command == "/priority":
        try:
            prompt = prompt[1].split(" ", maxsplit=1)
            task = prompt[0]
            new_priority = prompt[1].lower()
            change_priority(task, task_dict, new_priority)
        except IndexError:
            print("False Formatting. Please use the format: /priority <task> <low/medium/high>")
    
    elif command == "/help":
        print("""Command List:
        /add <task> or /create <task> - Add a new task
        /delete <task> - Delete a task by name or number
        /done <task> - Mark a task as done by name or number
        /show or /list - Show all tasks
        /priority <task> <low/medium/high> - Change the priority of a task
        /time - Show current time
        /reset - Delete every command
        /save - Save tasks to file
        /exit - Save and exit the program""")
    else:
        print("Invalid command. Type /help for the command list.")


def main():
    task_dict = load_tasks()
    print(get_time() + "\nWelcome to To-Do Manager!")
    print("""Type /help for the command list""")
    while True:
        prompt=input()
        handle_commands(prompt,task_dict)

if __name__ == "__main__":
    main()