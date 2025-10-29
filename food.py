# self.goto(random.randint(230, -230), random.randint(230, -230))




from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.penup()
        self.color('sky blue')
        self.speed('fastest')

    def refresh(self):
        x_position = random.randint(-230, 230)
        y_position = random.randint(-230, 230)
        self.goto(x_position, y_position)