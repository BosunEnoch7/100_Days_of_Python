#This code is for Reeborg world
# The height are unidentical
#Here is just to safe the code

from shutil import move


def turn_right():
    turn_left()
    turn_left()
    turn_left()

def jumb():
    turn_left()
    while wall_on_right(): #using while loop
        move()
    turn_right()
    move()
    turn_right()
    while front_is_clear():
        move()
    turn_left()

while not at_goal():
    if wall_in_front():
        jumb()
    else:
        move()
