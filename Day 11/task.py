# Day 11: Blackjack Capstone Project
import random
import os

logo = r'''
.------.            _     _            _    _            _
|A_  _ |.          | |   | |          | |  (_)          | |
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   <
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
      |  \/ K|                            _/ |
      `------'                           |__/
'''

# Card values. 11 is the Ace (it can drop to 1 when needed).
# Jack, Queen and King are each worth 10.
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def deal_card():
    """Return a random card from the deck."""
    return random.choice(cards)


def calculate_score(hand):
    """Return the total of a hand. Returns 0 for a Blackjack (Ace + 10-card)."""
    # A Blackjack is exactly 21 with only two cards.
    if sum(hand) == 21 and len(hand) == 2:
        return 0

    # If the hand is over 21 and holds an Ace (11), count that Ace as 1 instead.
    # The loop handles hands with more than one Ace.
    while sum(hand) > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)

    return sum(hand)


def compare(user_score, computer_score):
    """Decide who won. A score of 0 means Blackjack."""
    if user_score == computer_score:
        return "Draw 🙃"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack 😱"
    elif user_score == 0:
        return "Win with a Blackjack 😎"
    elif user_score > 21:
        return "You went over. You lose 😭"
    elif computer_score > 21:
        return "Opponent went over. You win 😁"
    elif user_score > computer_score:
        return "You win 😃"
    else:
        return "You lose 😤"


def show_score(score):
    """Display 'Blackjack' instead of 0."""
    return "Blackjack" if score == 0 else score


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def play_game():
    print(logo)

    user_cards = []
    computer_cards = []
    is_game_over = False

    # Everyone starts with two cards.
    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    # The player's turn.
    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"   Your cards: {user_cards}, current score: {show_score(user_score)}")
        print(f"   Computer's first card: {computer_cards[0]}")

        # The game ends right away on a Blackjack or if the player goes over 21.
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            answer = ""
            while answer not in ("y", "n"):
                answer = input("Type 'y' to get another card, type 'n' to pass: ").lower()
            if answer == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    # The computer's turn: it must keep drawing until it has 17 or more.
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"   Your final hand: {user_cards}, final score: {show_score(user_score)}")
    print(f"   Computer's final hand: {computer_cards}, final score: {show_score(computer_score)}")
    print(compare(user_score, computer_score))


if __name__ == "__main__":
    # Ask to play again after every game.
    while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower() == "y":
        clear_screen()
        play_game()