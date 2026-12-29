# Turtle Challenge 2: Draw a Dashed Line
from turtle import Turtle, Screen

tim = Turtle()
tim.shape("turtle")
tim.color("blue")

# Draw a bit, lift the pen, move a bit, put the pen down. Repeat.
for _ in range(15):
    tim.forward(10)
    tim.penup()
    tim.forward(10)
    tim.pendown()

screen = Screen()
screen.exitonclick()