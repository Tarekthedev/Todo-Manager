# To-Do Manager

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)

A simple command-line To-Do Manager written in Python. It lets you create, manage and track your tasks directly in the terminal.

## Features
- Add new tasks
- Delete tasks
- Mark tasks as completed
- Change task priority (low, medium, high)
- View all tasks and their status
- Save and load tasks using JSON
- Display the current date and time
- Reset all tasks
- Help command to list all available commands

## Requirements
* Python 3.x
* No external libraries needed

## Usage
Run the program:
```bash
python main.py
```
## Available Commands

| Command | Description |
|---|---|
| `/add <task>` | Add a new task |
| `/delete <task>` | Delete a task by name or number |
| `/done <task>` | Mark a task as completed |
| `/show` | Show all tasks |
| `/time` | Show the current date and time |
| `/priority <task> <low/medium/high>` | Change the priority of a task |
| `/reset` | Delete all tasks |
| `/save` | Save tasks |
| `/help` | Show all available commands |
| `/exit` | Save and exit the program |
| `/details <task>`           | Show details of a task                          |
| `/info`                             | Show project information                                                |
| `/licence`                                    | Show project licence                                                                        |

## Data Storage
Tasks are stored locally in a tasks.json file.

Each task contains:
- A completion status (Done or Not Done)
- A priority level (Low, Medium, or High)
- A creation timestamp

The status is represented as a boolean value:
- false – Not completed
- true – Completed

The priority is represented as a string value:
- low
- medium
- high

## License
This project is licensed under the MIT License. See the LICENSE file for details.

© 2026 Tarekthedev