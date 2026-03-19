from ..data_structures.singly_linked_list import SinglyLinkedList
from ..models.task import Task

class TaskService:
    def __init__(self):
        self.todo_list = SinglyLinkedList()

    def add_task(self, task: Task):
        self.todo_list.add_task(task)

    def add_task_front(self, task: Task):
        self.todo_list.add_task_front(task)

    def delete_task(self, task_id: int):
        return self.todo_list.delete_task(task_id)

    def find_task(self, task_id: int):
        return self.todo_list.find_task(task_id)

    def complete_task(self, task_id: int):
        return self.todo_list.complete_task(task_id)

    def update_task(self, task_id: int, title=None, description=None):
        return self.todo_list.update_task(task_id, title, description)

    def get_all_tasks(self):
        return self.todo_list.get_all_tasks()

    def reverse_list(self):
        self.todo_list.reverse()

    def count_tasks(self):
        return self.todo_list.count()

    def get_completed_tasks(self):
        return self.todo_list.get_completed_tasks()