from collections import deque

from base import DataStructure
from decorators import log_operation


class Queue(DataStructure):

    def __init__(self):
        self._items = deque()

    @log_operation
    def enqueue(self, value):
        self._items.append(value)

    @log_operation
    def dequeue(self):

        if self.is_empty():
            raise IndexError("Queue is empty")

        return self._items.popleft()

    def front(self):

        if self.is_empty():
            return None

        return self._items[0]

    def __iter__(self):

        for item in self._items:
            yield item

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue({list(self._items)})"

    def size(self):
        return len(self._items)

    def is_empty(self):
        return len(self._items) == 0