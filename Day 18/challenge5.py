# Turtle Challenge 5: Draw a Spirograph
# Draw many circles, turning a little between each one.
import random
import turtle as t

tim = t.Turtle()
t.colormode(255)
tim.speed("fastest")


def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)


def draw_spirograph(size_of_gap):
    """Draw circles around a centre point. A smaller gap means more circles."""
    for _ in range(int(360 / size_of_gap)):
        tim.color(random_color())
        tim.circle(100)
        tim.setheading(tim.heading() + size_of_gap)   # rotate a bit before the next circle


draw_spirograph(5)

screen = t.Screen()
screen.exitonclick()