# Turtle Challenge 1: Draw a Square
from turtle import Turtle, Screen

tim = Turtle()
tim.shape("turtle")
tim.color("red")

# A square has 4 sides and 4 right-angle turns.
for _ in range(4):
    tim.forward(100)
    tim.right(90)

screen = Screen()
screen.exitonclick()   # the window stays open until you click on it