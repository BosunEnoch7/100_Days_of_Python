# Day 12: Number Guessing Game
import random

logo = r'''
   ____                       _
  / ___|_   _  ___  ___ ___  | |_ ___ _ __
 | |  _| | | |/ _ \/ __/ __| | __/ _ \ '__|
 | |_| | |_| |  __/\__ \__ \ | ||  __/ |
  \____|\__,_|\___||___/___/  \__\___|_|
'''

# Constants are written in CAPITALS. They are global, so every function can read them.
EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5


def set_difficulty():
    """Ask for the level and return how many attempts the player gets."""
    level = ""
    while level not in ("easy", "hard"):
        level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    return EASY_LEVEL_TURNS if level == "easy" else HARD_LEVEL_TURNS


def get_guess():
    """Ask for a guess until the player types a whole number from 1 to 100."""
    while True:
        guess_text = input("Make a guess: ")
        if guess_text.isdigit() and 1 <= int(guess_text) <= 100:
            return int(guess_text)
        print("Please enter a whole number between 1 and 100.")


def check_answer(guess, answer, turns):
    """Compare the guess with the answer. Returns the attempts left."""
    if guess > answer:
        print("Too high.")
        return turns - 1
    elif guess < answer:
        print("Too low.")
        return turns - 1
    else:
        print(f"You got it! The answer was {answer}.")
        return turns


def game():
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    answer = random.randint(1, 100)
    # print(f"Psst, the answer is {answer}")   # un-comment to cheat while testing

    turns = set_difficulty()
    guess = 0

    # Keep going until the player guesses right or runs out of attempts.
    while guess != answer:
        print(f"You have {turns} attempts remaining to guess the number.")
        guess = get_guess()
        turns = check_answer(guess, answer, turns)

        if turns == 0:
            print(f"You've run out of guesses, you lose. The number was {answer}.")
            return
        elif guess != answer:
            print("Guess again.")


if __name__ == "__main__":
    game()
    while input("\nPlay again? Type 'y' or 'n': ").lower() == "y":
        game()