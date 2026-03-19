import tkinter as tk
from tkinter import messagebox, simpledialog
from .data_structures.singly_linked_list import SinglyLinkedList
from .models.task import Task

class TodoAppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo List - Singly Linked List")
        self.todo_list = SinglyLinkedList()
        self.task_id_counter = 1

        # GUI Elements
        self.listbox = tk.Listbox(root, width=60, height=15, font=("Arial", 10))
        self.listbox.pack(pady=10)

        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack()

        self.add_btn = tk.Button(self.btn_frame, text="Add Task", command=self.add_task, bg="lightblue")
        self.add_btn.grid(row=0, column=0, padx=5, pady=5)

        self.add_front_btn = tk.Button(self.btn_frame, text="Add at Front", command=self.add_task_front, bg="lightgreen")
        self.add_front_btn.grid(row=0, column=1, padx=5, pady=5)

        self.delete_btn = tk.Button(self.btn_frame, text="Delete Task", command=self.delete_task, bg="lightcoral")
        self.delete_btn.grid(row=0, column=2, padx=5, pady=5)

        self.complete_btn = tk.Button(self.btn_frame, text="Complete Task", command=self.complete_task, bg="lightyellow")
        self.complete_btn.grid(row=1, column=0, padx=5, pady=5)

        self.move_up_btn = tk.Button(self.btn_frame, text="Move Up", command=self.move_up, bg="lightcyan")
        self.move_up_btn.grid(row=1, column=1, padx=5, pady=5)

        self.move_down_btn = tk.Button(self.btn_frame, text="Move Down", command=self.move_down, bg="lightpink")
        self.move_down_btn.grid(row=1, column=2, padx=5, pady=5)

        self.update_btn = tk.Button(self.btn_frame, text="Update Task", command=self.update_task, bg="lightgray")
        self.update_btn.grid(row=2, column=0, padx=5, pady=5)

        self.display_all_btn = tk.Button(self.btn_frame, text="Display All", command=self.display_all, bg="white")
        self.display_all_btn.grid(row=2, column=1, padx=5, pady=5)

        self.display_completed_btn = tk.Button(self.btn_frame, text="Display Completed", command=self.display_completed, bg="white")
        self.display_completed_btn.grid(row=2, column=2, padx=5, pady=5)

        self.reverse_btn = tk.Button(self.btn_frame, text="Reverse List", command=self.reverse_list, bg="orange")
        self.reverse_btn.grid(row=3, column=0, padx=5, pady=5)

        self.count_btn = tk.Button(self.btn_frame, text="Count Tasks", command=self.count_tasks, bg="purple", fg="white")
        self.count_btn.grid(row=3, column=1, padx=5, pady=5)

        self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        tasks = self.todo_list.get_all_tasks()
        for task in tasks:
            status = "✓ Completed" if task.completed else "○ Pending"
            self.listbox.insert(tk.END, f"ID: {task.id} | {task.title} | {task.description} | {status}")

    def get_selected_task_id(self):
        selection = self.listbox.curselection()
        if not selection:
            return None
        item = self.listbox.get(selection[0])
        # Extract ID from "ID: X | ..."
        try:
            task_id_str = item.split(" | ")[0].split(": ")[1]
            return int(task_id_str)
        except (IndexError, ValueError):
            return None

    def add_task(self):
        title = simpledialog.askstring("Add Task", "Enter task title:")
        if not title:
            return
        description = simpledialog.askstring("Add Task", "Enter task description:")
        if description is None:
            description = ""
        task = Task(self.task_id_counter, title, description)
        self.todo_list.add_task(task)
        self.task_id_counter += 1
        self.refresh_list()
        messagebox.showinfo("Success", "Task added at the end.")

    def add_task_front(self):
        title = simpledialog.askstring("Add Task at Front", "Enter task title:")
        if not title:
            return
        description = simpledialog.askstring("Add Task at Front", "Enter task description:")
        if description is None:
            description = ""
        task = Task(self.task_id_counter, title, description)
        self.todo_list.add_task_front(task)
        self.task_id_counter += 1
        self.refresh_list()
        messagebox.showinfo("Success", "Task added at the front.")

    def delete_task(self):
        task_id = self.get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Warning", "Please select a task to delete.")
            return
        if self.todo_list.delete_task(task_id):
            messagebox.showinfo("Success", "Task deleted.")
            self.refresh_list()
        else:
            messagebox.showerror("Error", "Task not found.")

    def complete_task(self):
        task_id = self.get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Warning", "Please select a task to complete.")
            return
        if self.todo_list.complete_task(task_id):
            messagebox.showinfo("Success", "Task completed.")
            self.refresh_list()
        else:
            messagebox.showerror("Error", "Task not found.")

    def move_up(self):
        task_id = self.get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Warning", "Please select a task to move.")
            return
        if self.todo_list.move_up(task_id):
            self.refresh_list()
            messagebox.showinfo("Success", "Task moved up.")
        else:
            messagebox.showinfo("Info", "Task is already at the top or not found.")

    def move_down(self):
        task_id = self.get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Warning", "Please select a task to move.")
            return
        if self.todo_list.move_down(task_id):
            self.refresh_list()
            messagebox.showinfo("Success", "Task moved down.")
        else:
            messagebox.showinfo("Info", "Task is already at the bottom or not found.")

    def update_task(self):
        task_id = self.get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Warning", "Please select a task to update.")
            return
        task = self.todo_list.find_task(task_id)
        if not task:
            messagebox.showerror("Error", "Task not found.")
            return
        new_title = simpledialog.askstring("Update Task", "Enter new title:", initialvalue=task.title)
        if new_title is None:
            return
        new_desc = simpledialog.askstring("Update Task", "Enter new description:", initialvalue=task.description)
        if new_desc is None:
            new_desc = task.description
        self.todo_list.update_task(task_id, title=new_title, description=new_desc)
        self.refresh_list()
        messagebox.showinfo("Success", "Task updated.")

    def display_all(self):
        self.refresh_list()

    def display_completed(self):
        self.listbox.delete(0, tk.END)
        tasks = self.todo_list.get_completed_tasks()
        if not tasks:
            self.listbox.insert(tk.END, "No completed tasks.")
        else:
            for task in tasks:
                self.listbox.insert(tk.END, f"ID: {task.id} | {task.title} | {task.description} | ✓ Completed")

    def reverse_list(self):
        self.todo_list.reverse()
        self.refresh_list()
        messagebox.showinfo("Success", "List reversed.")

    def count_tasks(self):
        count = self.todo_list.count()
        messagebox.showinfo("Task Count", f"Total tasks: {count}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoAppGUI(root)
    root.mainloop()