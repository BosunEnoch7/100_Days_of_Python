# Day 19 Project: Turtle Race
# Six turtles, one bet. Each turtle is an INSTANCE of the Turtle class with its own state
# (its own colour and position).
import random
import sys
from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=500, height=400)

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-70, -40, -10, 20, 50, 80]

# Ask for a bet until the answer is one of the colours.
user_bet = None
while user_bet not in colors:
    user_bet = screen.textinput(
        title="Make your bet",
        prompt=f"Which turtle will win the race? ({', '.join(colors)}): ",
    )
    if user_bet is None:        # the player closed the box
        sys.exit()
    user_bet = user_bet.strip().lower()

# Make six turtles, each with its own colour and starting position.
all_turtles = []
for index in range(6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_positions[index])
    all_turtles.append(new_turtle)

# The race: every turtle moves a random distance each round.
# We check the finish line right after each move, so the FIRST turtle to cross wins.
is_race_on = True
while is_race_on:
    for turtle in all_turtles:
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)

        if turtle.xcor() > 230:                 # crossed the finish line
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
            break

screen.exitonclick()