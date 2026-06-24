from turtle import Screen,Turtle
screen=Screen()
screen.setup(800,600)
screen.bgcolor("lightcyan1")
screen.title("WELCOME USERS")
writer=Turtle()
writer.hideturtle()
writer.penup()
writer.goto(x=0,y=230)
writer.pencolor("green")
writer.pendown()
writer.write(f"*********-WELCOME USERS-*********",font=("Arial",40,"bold"),align="center")

r_name=screen.textinput(title="RIGHT PADDLE ",prompt="Enter Your Name: ")
l_name=screen.textinput(title="LEFT PADDLE ",prompt="Enter Your Name: ")

screen.clear()