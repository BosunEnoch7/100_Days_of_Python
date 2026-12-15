# Day 9: Secret Auction
import os
import art

# Dictionary that stores every bid: {name: bid amount}
bids = {}


def clear_screen():
    """Clear the terminal so the next bidder can't see earlier bids."""
    os.system("cls" if os.name == "nt" else "clear")


def find_highest_bidder(bidding_record):
    """Loop through the dictionary and print the highest bidder."""
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")


print(logo)
print("Welcome to the secret auction program.")

bidding_finished = False
while not bidding_finished:
    name = input("What is your name?: ")

    # Make sure the bid is a number.
    try:
        price = float(input("What's your bid?: $"))
    except ValueError:
        print("Please enter a number for your bid.\n")
        continue

    # Save the bid in the dictionary (name is the key, bid is the value).
    bids[name] = price

    # Ask if there is another bidder. Keep asking until the answer is yes or no.
    answer = ""
    while answer not in ("yes", "no"):
        answer = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()

    if answer == "no":
        bidding_finished = True
        find_highest_bidder(bids)
    else:
        clear_screen()