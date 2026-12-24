# Day 15: Coffee Machine

# The menu is a dictionary of dictionaries: each drink has ingredients and a cost.
MENU = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 3.0,
    },
}

# What the machine currently holds.
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


def is_resource_sufficient(order_ingredients):
    """Return True if the machine has enough of every ingredient for the drink."""
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True


def process_coins():
    """Ask for coins and return the total money inserted."""
    print("Please insert coins.")
    total = 0
    total += ask_for_coins("quarters") * 0.25
    total += ask_for_coins("dimes") * 0.10
    total += ask_for_coins("nickels") * 0.05
    total += ask_for_coins("pennies") * 0.01
    return round(total, 2)


def ask_for_coins(coin_name):
    """Ask 'how many <coin>?' until the user types a whole number."""
    while True:
        answer = input(f"How many {coin_name}?: ")
        if answer.isdigit():
            return int(answer)
        print("Please enter a whole number.")


def is_transaction_successful(money_received, drink_cost):
    """Return True if the payment covers the drink. Gives change or a refund."""
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        if change > 0:
            print(f"Here is ${change} in change.")
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False


def make_coffee(drink_name, order_ingredients):
    """Take the ingredients out of the machine's resources."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name} ☕. Enjoy!")


def print_report(profit):
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${profit}")


# ---------- The machine ----------
profit = 0
is_on = True

while is_on:
    choice = input("\nWhat would you like? (espresso/latte/cappuccino): ").lower()

    if choice == "off":
        # Secret command for the maintainer: turn the machine off.
        is_on = False
    elif choice == "report":
        print_report(profit)
    elif choice in MENU:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_transaction_successful(payment, drink["cost"]):
                profit += drink["cost"]
                make_coffee(choice, drink["ingredients"])
    else:
        print("Sorry, that's not on the menu.")