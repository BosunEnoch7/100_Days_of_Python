# Day 13: Debugging
# Each exercise shows the BUG (commented out) and the FIX.


# ---------------------------------------------------------------
# Exercise 12: Debugging Odd or Even
# ---------------------------------------------------------------
# BUG: "=" assigns a value. To COMPARE two values you need "==".
#
#   number = int(input("Which number do you want to check? "))
#   if number % 2 = 0:
#       print("This is an even number.")
#   else:
#       print("This is an odd number.")

def odd_or_even(number):
    if number % 2 == 0:          # FIX: == compares
        print("This is an even number.")
    else:
        print("This is an odd number.")


# ---------------------------------------------------------------
# Exercise 13: Debugging Leap Year
# ---------------------------------------------------------------
# BUG: input() returns TEXT, so "2000" % 4 crashes with a TypeError.
#
#   year = input("Which year do you want to check? ")
#   if year % 4 == 0: ...
#
# FIX: convert to a number with int() before doing math.
# Rule: divisible by 4, but not by 100, unless it is also divisible by 400.

def is_leap_year(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False


# ---------------------------------------------------------------
# Exercise 14: Debugging FizzBuzz
# ---------------------------------------------------------------
# BUG 1: "or" prints FizzBuzz for any number divisible by 3 OR 5.
#        FizzBuzz must be for numbers divisible by 3 AND 5.
# BUG 2: the condition that prints "FizzBuzz" must be checked FIRST,
#        otherwise "Fizz" or "Buzz" catches the number before it.
#
#   for number in range(1, 101):
#       if number % 3 == 0 or number % 5 == 0:
#           print("FizzBuzz")
#       elif number % 3 == 0:
#           print("Fizz")
#       elif number % 5 == 0:
#           print("Buzz")
#       else:
#           print([number])        # BUG 3: this prints a list, not the number

def fizzbuzz():
    for number in range(1, 101):
        if number % 3 == 0 and number % 5 == 0:   # FIX: and
            print("FizzBuzz")
        elif number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        else:
            print(number)                          # FIX: print the number itself


# ---------------------------------------------------------------
# Debugging with print(): see what your variables really hold
# ---------------------------------------------------------------
def mutate(a_list):
    b_list = []
    for item in a_list:
        new_item = item * 2
        print(f"item: {item}, new_item: {new_item}")   # temporary debug print
        b_list.append(new_item)
    print(b_list)


# ---------------------------------------------------------------
# Run everything
# ---------------------------------------------------------------
if __name__ == "__main__":
    print("--- Odd or Even ---")
    odd_or_even(7)
    odd_or_even(10)

    print("\n--- Leap Year ---")
    for y in (1900, 2000, 2024, 2026):
        print(y, "is a leap year" if is_leap_year(y) else "is not a leap year")

    print("\n--- FizzBuzz (1 to 100) ---")
    fizzbuzz()

    print("\n--- print() debugging ---")
    mutate([1, 2, 3, 5, 8, 13])