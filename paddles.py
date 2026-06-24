from turtle import Turtle
class Paddle(Turtle):
    def __init__(self,place):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.goto(place)
        self.shapesize(5,1)

    def Up(self):
        self.goto(x=self.xcor(),y=self.ycor()+50)

    def Down(self):
        self.goto(x=self.xcor(),y=self.ycor()-50)

    def extend(self):
        self.shapesize(11,1)