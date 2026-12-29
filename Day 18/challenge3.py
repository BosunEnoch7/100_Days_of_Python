# Turtle Challenge 3: Draw Different Shapes
# Start with a triangle and keep going up to a decagon (10 sides),
# each one in a different colour.
import random
from turtle import Turtle, Screen

tim = Turtle()
colours = ["CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue",
           "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]


def draw_shape(num_sides):
    """Draw a shape with the given number of sides."""
    angle = 360 / num_sides                # the turn angle for a regular shape
    for _ in range(num_sides):
        tim.forward(100)
        tim.right(angle)


for shape_side_n in range(3, 11):
    tim.color(random.choice(colours))      # a new colour for each shape
    draw_shape(shape_side_n)

screen = Screen()
screen.exitonclick()