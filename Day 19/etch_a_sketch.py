# Day 19: Etch A Sketch
# Keys:  W = forwards   S = backwards   A = turn left   D = turn right   C = clear
# This uses event listeners: the screen waits for a key press, then calls a function.
from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()


def move_forwards():
    tim.forward(10)


def move_backwards():
    tim.backward(10)


def turn_left():
    tim.setheading(tim.heading() + 10)     # counter-clockwise


def turn_right():
    tim.setheading(tim.heading() - 10)     # clockwise


def clear():
    tim.clear()          # wipe the drawing
    tim.penup()
    tim.home()           # back to the centre
    tim.pendown()


screen.listen()          # start listening for key presses

# onkey is a HIGHER ORDER FUNCTION: we give it the function to call. No brackets!
screen.onkey(key="w", fun=move_forwards)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=turn_left)
screen.onkey(key="d", fun=turn_right)
screen.onkey(key="c", fun=clear)

screen.exitonclick()