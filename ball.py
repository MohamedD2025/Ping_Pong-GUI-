from turtle import Turtle
class Ball(Turtle):
    def __init__(self):
        super().__init__()

        self.color("white")
        self.shape("circle")
        self.penup()
        self.shapesize(1)

        self.x_move=10
        self.y_move=10

