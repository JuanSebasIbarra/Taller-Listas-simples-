# Todo List Application using Singly Linked Lists

This is a Python implementation of a Todo List Application using singly linked lists, object-oriented programming, and native Python code only. All operations are implemented manually using pointers, without any built-in list methods or external libraries.

## Project Structure

- `models/task.py`: Task class
- `models/node.py`: Node class for the linked list
- `data_structures/singly_linked_list.py`: SinglyLinkedList class with all operations
- `services/task_service.py`: Service layer for task management
- `gui.py`: Graphical User Interface using Tkinter
- `main.py`: Entry point to launch the GUI

## Features

- Add tasks (at end or front)
- Delete tasks by ID
- Complete tasks
- Update task information
- Move tasks up or down in priority (using pointer manipulation)
- Display all tasks
- Display completed tasks
- Reverse the entire list
- Count total tasks

All operations use manual pointer traversal with while loops, ensuring low-level understanding of linked lists.

## Running the Application

Run the application using:
```bash
cd /home/sebastian/Universidad/Listas Simples
python -m todo_app.main
```

This will launch the graphical interface where you can interact with the todo list using buttons and dialogs.