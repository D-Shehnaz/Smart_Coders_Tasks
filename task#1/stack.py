from base import DataStructure
from decorators import log_operation


class Stack(DataStructure):

    def __init__(self):
        self._items = []

    @log_operation
    def push(self, value):
        self._items.append(value)

    @log_operation
    def pop(self):

        if self.is_empty():
            raise IndexError("Stack is empty")

        return self._items.pop()

    def peek(self):

        if self.is_empty():
            return None

        return self._items[-1]

    def __iter__(self):

        for item in reversed(self._items):
            yield item

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Stack({self._items})"

    def size(self):
        return len(self._items)

    def is_empty(self):
        return len(self._items) == 0