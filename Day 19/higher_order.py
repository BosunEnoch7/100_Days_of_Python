# Day 19: Higher Order Functions
# A higher order function is a function that takes ANOTHER function as an input.

def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


def calculator(n1, n2, func):
    """Do any calculation: the third input is the function that does the work."""
    return func(n1, n2)


# Pass the function WITHOUT brackets. Brackets would run it straight away.
print(calculator(10, 5, add))        # 15
print(calculator(10, 5, multiply))   # 50
print(calculator(10, 5, divide))     # 2.0