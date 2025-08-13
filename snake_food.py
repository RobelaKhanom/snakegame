import random
from turtle import Turtle

class SnakeFood(Turtle):
    '''This class creates the food for the snake in the snake game'''

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        self.shapesize(0.5, 0.5)
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        self.x = random.randint(-250, 250)
        self.y = random.randint(-250,250)
        self.goto(self.x, self.y)