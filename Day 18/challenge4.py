# Turtle Challenge 4: Generate a Random Walk
# Also uses: a tuple for each colour, and "import turtle as t" (an alias).
import random
import turtle as t

tim = t.Turtle()
t.colormode(255)       # so colours can be given as (r, g, b) numbers from 0 to 255


def random_color():
    """Return a random colour as a tuple (r, g, b)."""
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)


directions = [0, 90, 180, 270]   # right, up, left, down

tim.pensize(15)                  # a thick line
tim.speed("fastest")

for _ in range(200):
    tim.color(random_color())
    tim.forward(30)
    tim.setheading(random.choice(directions))

screen = t.Screen()
screen.exitonclick()