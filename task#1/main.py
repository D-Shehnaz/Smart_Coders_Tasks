from linked_list import LinkedList
from stack import Stack
from queue_ds import Queue

from monitor import (
    DataStructureMonitor,
    monitor
)


def print_structure(ds):

    print(f"\nType : {type(ds).__name__}")
    print(f"Size : {ds.size()}")

    for item in ds:
        print(item, end=" ")

    print()


def linked_list_demo():

    print("\nLINKED LIST DEMO")

    ll = LinkedList()

    ll.append(10)
    ll.append(20)
    ll.append(30)

    print(ll)

    print("Search 20:", ll.search(20))

    ll.delete(20)

    print(ll)

    print("Forward Traversal:")

    for item in ll:
        print(item)

    print("Reverse Traversal:")

    for item in ll.reverse_generator():
        print(item)

    return ll


def stack_demo():

    print("\nSTACK DEMO")

    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print(stack)

    print("Pop:", stack.pop())

    print("Peek:", stack.peek())

    return stack


def queue_demo():

    print("\nQUEUE DEMO")

    q = Queue()

    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)

    print(q)

    print("Dequeue:", q.dequeue())

    print("Front:", q.front())

    return q


if __name__ == "__main__":

    with DataStructureMonitor():

        ll = linked_list_demo()
        stack = stack_demo()
        queue = queue_demo()

        print("\nPOLYMORPHISM DEMO")

        structures = [
            ll,
            stack,
            queue
        ]

        for ds in structures:
            print_structure(ds)

    with monitor():

        s = Stack()

        s.push(100)
        s.push(200)

        print(s)