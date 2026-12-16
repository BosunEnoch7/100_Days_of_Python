# Day 10: Calculator
import os

logo = r'''
 _____________________
|  _________________  |
| | Calculator   0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|
'''


# ---------- The four operations, each one its own function ----------

def add(n1, n2):
    """Return n1 plus n2."""
    return n1 + n2


def subtract(n1, n2):
    """Return n1 minus n2."""
    return n1 - n2


def multiply(n1, n2):
    """Return n1 multiplied by n2."""
    return n1 * n2


def divide(n1, n2):
    """Return n1 divided by n2."""
    return n1 / n2


# A dictionary links each symbol to its function.
# operations["+"] is the add function, so operations["+"](2, 3) gives 5.
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


# ---------- Helpers ----------

def get_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def tidy(number):
    """Show 5.0 as 5, and trim long decimals like 0.30000000000000004."""
    return int(number) if number == int(number) else round(number, 8)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# ---------- The calculator ----------

def calculator():
    """Run one calculation session. Returns True if the user wants a new one."""
    print(logo)
    num1 = get_number("What's the first number?: ")

    while True:
        # Show the available operations.
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Pick an operation: ")
        if operation_symbol not in operations:
            print("That's not a valid operation.\n")
            continue

        num2 = get_number("What's the next number?: ")
        if operation_symbol == "/" and num2 == 0:
            print("You can't divide by zero.\n")
            continue

        # Look up the function in the dictionary and call it.
        calculation_function = operations[operation_symbol]
        answer = calculation_function(num1, num2)
        print(f"{tidy(num1)} {operation_symbol} {tidy(num2)} = {tidy(answer)}")

        choice = input(
            f"\nType 'y' to keep calculating with {tidy(answer)}, "
            "'n' to start a new calculation, or 'q' to quit: "
        ).lower()
        if choice == "y":
            num1 = answer           # the answer becomes the first number
        elif choice == "n":
            return True             # start over
        else:
            return False            # quit


while calculator():
    clear_screen()

print("Goodbye!")