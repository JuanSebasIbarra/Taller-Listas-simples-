from ..models.node import Node
from ..models.task import Task

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def add_task(self, task: Task):
        new_node = Node(task)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def add_task_front(self, task: Task):
        new_node = Node(task)
        new_node.next = self.head
        self.head = new_node

    def delete_task(self, task_id: int):
        current = self.head
        prev = None

        while current:
            if current.task.id == task_id:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next

        return False

    def find_task(self, task_id: int):
        current = self.head
        while current:
            if current.task.id == task_id:
                return current.task
            current = current.next
        return None

    def complete_task(self, task_id: int):
        task = self.find_task(task_id)
        if task:
            task.completed = True
            return True
        return False

    def update_task(self, task_id: int, title=None, description=None):
        task = self.find_task(task_id)
        if not task:
            return False

        if title:
            task.title = title
        if description:
            task.description = description

        return True

    def get_all_tasks(self):
        tasks = []
        current = self.head

        while current:
            tasks.append(current.task)
            current = current.next

        return tasks

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def move_up(self, task_id: int):
        if not self.head or self.head.task.id == task_id:
            return False  # Already first or not found

        current = self.head
        prev = None

        while current.next and current.next.task.id != task_id:
            prev = current
            current = current.next

        if not current.next:
            return False  # Not found

        node_to_move = current.next
        current.next = node_to_move.next
        node_to_move.next = current

        if prev:
            prev.next = node_to_move
        else:
            self.head = node_to_move

        return True

    def move_down(self, task_id: int):
        current = self.head
        prev = None

        while current and current.task.id != task_id:
            prev = current
            current = current.next

        if not current or not current.next:
            return False  # Not found or already last

        next_node = current.next
        current.next = next_node.next
        next_node.next = current

        if prev:
            prev.next = next_node
        else:
            self.head = next_node

        return True

    def count(self):
        count = 0
        current = self.head

        while current:
            count += 1
            current = current.next

        return count

    def get_completed_tasks(self):
        result = []
        current = self.head

        while current:
            if current.task.completed:
                result.append(current.task)
            current = current.next

        return result