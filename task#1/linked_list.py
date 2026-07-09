from base import DataStructure
from decorators import log_operation


class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList(DataStructure):

    def __init__(self):
        self.head = None
        self._size = 0

    @log_operation
    def append(self, value):

        new_node = Node(value)

        if self.head is None:
            self.head = new_node

        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = new_node

        self._size += 1

    @log_operation
    def delete(self, value):

        if self.head is None:
            return

        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            return

        current = self.head

        while current.next:

            if current.next.data == value:
                current.next = current.next.next
                self._size -= 1
                return

            current = current.next

    @log_operation
    def search(self, value):

        current = self.head

        while current:

            if current.data == value:
                return True

            current = current.next

        return False

    def reverse_generator(self):

        values = list(self)

        for value in reversed(values):
            yield value

    def __iter__(self):

        current = self.head

        while current:
            yield current.data
            current = current.next

    def __len__(self):
        return self._size

    def __repr__(self):
        return f"LinkedList({list(self)})"

    def size(self):
        return self._size

    def is_empty(self):
        return self._size == 0