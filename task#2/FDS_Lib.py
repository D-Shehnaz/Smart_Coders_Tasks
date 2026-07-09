from functools import reduce

# Functional Data Structure Library

def map_list(func, data):
    return list(map(func, data))


def filter_list(predicate, data):
    return list(filter(predicate, data))


def reduce_list(func, data):
    return reduce(func, data)


def append_item(item):
    """Closure for appending an item."""
    def operation(data):
        return data + [item]
    return operation


def remove_item(item):
    """Closure for removing an item."""
    def operation(data):
        return [x for x in data if x != item]
    return operation


def sort_list(reverse=False):
    """Closure for sorting."""
    def operation(data):
        return sorted(data, reverse=reverse)
    return operation


def square_numbers(data):
    return map_list(lambda x: x*x, data)


def even_numbers(data):
    return filter_list(lambda x: x % 2 == 0, data)


def sum_numbers(data):
    return reduce_list(lambda x, y: x + y, data)


# Example Usage

numbers = [5, 3, 8, 1, 2]

print("Original:", numbers)

print("Squares:", square_numbers(numbers))

print("Even:", even_numbers(numbers))

print("Sum:", sum_numbers(numbers))

add10 = append_item(10)
print("Append 10:", add10(numbers))

remove3 = remove_item(3)
print("Remove 3:", remove3(numbers))

ascending = sort_list()
print("Sorted:", ascending(numbers))

descending = sort_list(True)
print("Reverse Sorted:", descending(numbers))