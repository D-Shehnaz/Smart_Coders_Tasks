from .exceptions import NegativeNumberError

def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def square_root(n):
    if n < 0:
        raise NegativeNumberError("Negative number not allowed.")
    return n ** 0.5