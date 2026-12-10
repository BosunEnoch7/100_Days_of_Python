#This code is for Reeborg world
#Here is just to safe the code
from shutil import move


def turn_right():
    turn_left()
    turn_left()
    turn_left()

#using while loop
while front_is_clear():
    move()
turn_left()

while not at_goal():
    if right_is_clear():
        turn_right()
    elif front_is_clear():
        move()
    else:
        turn_left()
