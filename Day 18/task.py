# Day 18 Project: Hirst Painting (colour extraction + painting in one file)
#
# If you have colorgram installed (pip install colorgram.py) and an image called
# image.jpg in the same folder, the colours are taken from that image.
# Otherwise the built-in colours below are used, so the program always runs.
import os
import random
import turtle as turtle_module

IMAGE_FILE = "image.jpg"

DEFAULT_COLORS = [
    (207, 160, 82), (54, 88, 130), (145, 91, 40), (140, 26, 49),
    (222, 206, 107), (132, 177, 203), (158, 46, 83), (45, 55, 104),
    (170, 160, 39), (129, 189, 143), (83, 20, 44), (37, 43, 67),
    (186, 94, 108), (187, 140, 170), (84, 117, 168), (59, 39, 22),
    (79, 153, 165), (192, 97, 76), (68, 163, 94),
]


def get_colors():
    """Return a list of (r, g, b) tuples to paint with."""
    try:
        import colorgram
    except ImportError:
        print("colorgram is not installed, using the built-in colours.")
        return DEFAULT_COLORS

    if not os.path.exists(IMAGE_FILE):
        print(f"{IMAGE_FILE} not found, using the built-in colours.")
        return DEFAULT_COLORS

    rgb_colors = []
    for color in colorgram.extract(IMAGE_FILE, 30):      # the 30 most common colours
        r = color.rgb.r
        g = color.rgb.g
        b = color.rgb.b

        # Skip near-white colours, they are just the background.
        if r > 235 and g > 235 and b > 235:
            continue

        rgb_colors.append((r, g, b))

    return rgb_colors or DEFAULT_COLORS


def paint(color_list):
    """Draw a 10 x 10 grid of dots, 20 pixels wide and 50 pixels apart."""
    tim = turtle_module.Turtle()
    tim.speed("fastest")
    tim.penup()
    tim.hideturtle()

    # Move to the bottom-left corner so the whole grid fits on screen.
    tim.setheading(225)
    tim.forward(300)
    tim.setheading(0)

    number_of_dots = 100

    for dot_count in range(1, number_of_dots + 1):
        tim.dot(20, random.choice(color_list))
        tim.forward(50)

        # After every 10th dot, go up one row and back to the left edge.
        if dot_count % 10 == 0:
            tim.setheading(90)
            tim.forward(50)
            tim.setheading(180)
            tim.forward(500)
            tim.setheading(0)


turtle_module.colormode(255)
paint(get_colors())

screen = turtle_module.Screen()
screen.exitonclick()