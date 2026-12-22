# Day 14: Higher Lower Game
# Guess which of two countries has the bigger population.
import random
import os

logo = r'''
 _   _ _       _
| | | (_) __ _| |__   ___ _ __
| |_| | |/ _` | '_ \ / _ \ '__|
|  _  | | (_| | | | |  __/ |
|_| |_|_|\__, |_| |_|\___|_|
         |___/
 _
| |    _____      _____ _ __
| |   / _ \ \ /\ / / _ \ '__|
| |__| (_) \ V  V /  __/ |
|_____\___/ \_/\_/ \___|_|
'''

vs = r'''
 __     __
 \ \   / /__
  \ \ / / __|
   \ V /\__ \
    \_/ |___/
'''

# The game data: a LIST of DICTIONARIES. Populations are approximate, in millions.
data = [
    {"name": "India", "population": 1428, "region": "Asia"},
    {"name": "China", "population": 1425, "region": "Asia"},
    {"name": "the United States", "population": 340, "region": "North America"},
    {"name": "Indonesia", "population": 278, "region": "Asia"},
    {"name": "Pakistan", "population": 240, "region": "Asia"},
    {"name": "Nigeria", "population": 224, "region": "Africa"},
    {"name": "Brazil", "population": 216, "region": "South America"},
    {"name": "Bangladesh", "population": 173, "region": "Asia"},
    {"name": "Russia", "population": 144, "region": "Europe and Asia"},
    {"name": "Mexico", "population": 129, "region": "North America"},
    {"name": "Ethiopia", "population": 126, "region": "Africa"},
    {"name": "Japan", "population": 124, "region": "Asia"},
    {"name": "the Philippines", "population": 117, "region": "Asia"},
    {"name": "Egypt", "population": 112, "region": "Africa"},
    {"name": "Turkey", "population": 85, "region": "Europe and Asia"},
    {"name": "Germany", "population": 84, "region": "Europe"},
    {"name": "the United Kingdom", "population": 68, "region": "Europe"},
    {"name": "South Africa", "population": 60, "region": "Africa"},
    {"name": "Kenya", "population": 55, "region": "Africa"},
    {"name": "Canada", "population": 40, "region": "North America"},
    {"name": "Ghana", "population": 34, "region": "Africa"},
    {"name": "Australia", "population": 27, "region": "Oceania"},
]


def format_data(account):
    """Turn one dictionary into a readable line."""
    return f"{account['name']} (in {account['region']})"


def check_answer(guess, a_population, b_population):
    """Return True if the player's guess ('a' or 'b') is the bigger country."""
    if a_population > b_population:
        return guess == "a"
    else:
        return guess == "b"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def game():
    print(logo)
    score = 0
    game_should_continue = True
    account_b = random.choice(data)

    while game_should_continue:
        # The winner of the last round becomes the new A. Then pick a fresh B.
        account_a = account_b
        account_b = random.choice(data)
        while account_a == account_b:
            account_b = random.choice(data)

        print(f"Compare A: {format_data(account_a)}.")
        print(vs)
        print(f"Against B: {format_data(account_b)}.")

        guess = ""
        while guess not in ("a", "b"):
            guess = input("Which country has more people? Type 'A' or 'B': ").lower()

        # Wipe the screen so the next round looks fresh.
        clear_screen()
        print(logo)

        is_correct = check_answer(guess, account_a["population"], account_b["population"])

        if is_correct:
            score += 1
            print(f"You're right! Current score: {score}.")
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}")


if __name__ == "__main__":
    game()