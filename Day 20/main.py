# main.py: Days 20 and 21 combined.
# Every part is tagged:  [DAY 20]  = written on Day 20,  [DAY 21]  = added on Day 21.
import time
from tkinter import TclError
from turtle import Screen, Terminator

from snake import Snake                  # [DAY 20]
from food import Food                    # [DAY 21]
from scoreboard import Scoreboard        # [DAY 21]

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)          

snake = Snake()                         
food = Food()                            
scoreboard = Scoreboard()              

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


game_is_on = True
try:
    while game_is_on:
        screen.update()
        time.sleep(0.1)
        snake.move()

        if snake.head.distance(food) < 15:
            food.refresh()
            snake.extend()
            scoreboard.increase_score()

        # [DAY 21] collision with the wall
        if (snake.head.xcor() > 280 or snake.head.xcor() < -280
                or snake.head.ycor() > 280 or snake.head.ycor() < -280):
            game_is_on = False
            scoreboard.game_over()

        # [DAY 21] collision with the tail. Slicing [1:] skips the head (position 0).
        for segment in snake.segments[1:]:
            if snake.head.distance(segment) < 10:
                game_is_on = False
                scoreboard.game_over()
                break
except (Terminator, TclError):
    pass                       

if not game_is_on:
    screen.update()            
    screen.exitonclick()