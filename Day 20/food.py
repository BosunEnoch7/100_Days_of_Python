# Day 21: the Food class. It INHERITS from Turtle, so a Food object is a Turtle
# that also knows how to move to a random spot.
import random
from turtle import Turtle


class Food(Turtle):

    def __init__(self):
        super().__init__()                 # set up everything a Turtle has
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)   # 10 x 10 pixels
        self.color("blue")
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        """Jump to a new random spot on the screen."""
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)