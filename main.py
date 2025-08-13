from turtle import Screen
from snake import Snake
from snake_food import SnakeFood
import time
from scoreboard import Scoreboard

screen_width = 600
screen_height = 600
screen = Screen()
screen.bgcolor("black")
screen.setup(width=screen_width, height=screen_height)
screen.title("My Snake Game")
screen.tracer(0)

snake = Snake()
food = SnakeFood()
score = Scoreboard()
screen.listen()

screen.onkeypress(snake.turn_left, "Left")
screen.onkeypress(snake.turn_right, "Right")
screen.onkeypress(snake.up, "Up")
screen.onkeypress(snake.down, "Down")

game_on = True
while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move(screen,screen_width,screen_height)

    if snake.head.distance(food) < 15:
        food.refresh()
        score.increase_score()
        snake.snake_grow()

    if snake.head.ycor() <= -(screen_height/2 - 20) or snake.head.ycor() >= (screen_height/2 - 20) or snake.head.xcor() >= (screen_width/2 - 20) or snake.head.xcor() <= -(screen_width/2 -20):
        game_on = False
        score.game_over()

    for segment in snake.snake_list[1:]:
        if snake.head.distance(segment) < 10:
            game_on = False
            score.game_over()

screen.exitonclick()