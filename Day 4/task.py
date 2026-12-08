import random

user_choice = int(input("What do you want to pick? Type 0 for Rock, 1 for Paper, 2 for Scissors\n"))
computer_choice = random.randint(0, 2)

if user_choice < 0 or user_choice > 2:
    print("Invalid number. Try 0, 1, or 2.")
elif user_choice == computer_choice:
    print("Draw!")
elif (user_choice == 0 and computer_choice == 2) or \
     (user_choice == 1 and computer_choice == 0) or \
     (user_choice == 2 and computer_choice == 1):
    print("You Win!")
else:
    print("You Lose!")