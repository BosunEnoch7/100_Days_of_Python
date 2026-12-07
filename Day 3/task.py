print('You\'re welcome to Treasure Island Game')
choice1 = input('Choose "left" or "right" to continue the game\n').lower()

if choice1 == "left":
    choice2 = input('Welcome to the lake, would you want to "swim" or "wait"?\n').lower()
    if choice2 == "wait":
        choice3 = input('Why you wait, guess the treasure snack "burger", '
        '"cheese" or a "plantain chips"\n').lower()
        if choice3 == "cheese":
            print('Yes! You\'ve got the Treasure, Congratulations, You won.')
        elif choice3 == "burger":
            print('You\'re bad at making the choices, Owl! You LOSE')
        else:
            print("You lost this time, honorably, Try your luck again")
    else:
        print("You made the wring choice, Game Over")
        print("Try again, Night Owl")
else:
    print("You fell into a hole! Game Over")