import random
import users
from turtle import Screen,Turtle
from ball import Ball
from paddles import Paddle
from score_board import Score
import time

window=Screen()
window.setup(width=800,height=600)
window.title("PING PONG GAME")
window.bgcolor("black")



ball=Ball()
r_paddle=Paddle((380,0))
l_paddle=Paddle((-380,0))
score=Score()

window.tracer(0)

sam=Turtle()
sam.hideturtle()
sam.penup()
sam.goto(0,0)
sam.pencolor("blue")
sam.pendown()


def listen():
    window.listen()
    window.onkey(r_paddle.Up,"Up")
    window.onkey(r_paddle.Down,"Down")

    window.onkey(l_paddle.Up,"w")
    window.onkey(l_paddle.Down,"s")

listen()

game_on=True
sleep_time=0.1
r_power_counter=0
l_power_counter=0

while game_on and r_paddle.ycor()<=300 or r_paddle.ycor()>=-300 or l_paddle.ycor()<=300 or l_paddle.ycor()>=-300:

        window.update()
        time.sleep(sleep_time)
        
        ball.goto(x=ball.xcor()+ball.x_move,y=ball.ycor()+ball.y_move)

        if ball.ycor()>=285 or ball.ycor()<=-285:
            ball.y_move*=-1

        if ball.distance(r_paddle)<50 or ball.distance(l_paddle)<50:
            ball.x_move*=-1
            sleep_time*=0.9
        if ball.xcor()>405:
            ball.goto(0,0)
            ball.x_move*=-1
            sleep_time=0.1
            score.l_score()
            ball.x_move=random.choice([-1,1,1.1,-1.1,1.2])*ball.x_move
            ball.y_move=random.choice([-1,1,1.1,-1.1,1.2])*ball.y_move

        if ball.xcor()<-405:
            ball.goto(0,0)
            ball.x_move*=-1
            sleep_time=0.1
            score.r_score()
            ball.x_move=random.choice([-1,1,1.1,-1.1,1.2])*ball.x_move
            ball.y_move=random.choice([-1,1,1.1,-1.1,1.2])*ball.y_move

        if r_power_counter==0 or l_power_counter==0:
            
            if r_power_counter==0:
                if (score.left_score==4 and score.right_score>0):
                        if window.textinput(title="RIGHT PADDLE ☠️💎" ,prompt="USE FULL POWER? ☠️💎 [Y/n]: ").lower() in ["yes","y"]:
                            r_power_counter+=1
                            score.right_score=0
                            score.update_score()
                            r_paddle.extend()
                            r_power_counter=1
                            listen()

            if l_power_counter==0:
                if(score.right_score==4 and score.left_score>0):
                        if window.textinput(title="LEFT PADDLE ☠️💎" ,prompt="USE FULL POWER? ☠️💎 [Y/n]: ").lower() in ["yes","y"]:
                            l_power_counter+=1
                            score.left_score=0
                            score.update_score()
                            l_paddle.extend()
                            l_power_counter=1
                            listen()

                window.bgcolor("black")
            

        if score.left_score==5 or score.right_score==5:
            time.sleep(1)
            window.clear()
            window.bgcolor("lightgreen")
            if score.left_score==5:
                sam.write(f"CONGRATULATIONS!!!, {users.l_name}",font=("Arial",25,"normal"),align="center")
                time.sleep(1.5)
                window.clear()
                window.bgcolor("gray")
            elif score.right_score==5:
                sam.write(f"CONGRATULATIONS!!!, {users.r_name}",font=("Arial",25,"normal"),align="center")
                time.sleep(1.5)
                window.clear()
                window.bgcolor("gray")
            if window.textinput("AGAIN OR EXIT? ",prompt="AGAIN? [Y/n]: ").lower() in ["yes","y"]:
                score.left_score=0
                score.right_score=0
                r_power_counter=0
                l_power_counter=0
                window.clear()
            
                
                                



                window.bgcolor("black")
                window.tracer(0)



                ball=Ball()
                r_paddle=Paddle((380,0))
                l_paddle=Paddle((-380,0))
                score=Score()


                listen()

            else:
                window.bgcolor("blue")
                sam.goto(0,0)
                sam.pendown()
                sam.pencolor("white")
                sam.write(f"Press any key to EXIT \nGoodBye 😘🤗",font=("Arial",30,"normal"),align="center")
                break
        if (r_paddle.ycor()>300 or r_paddle.ycor()<-300) or (l_paddle.ycor()>300 or l_paddle.ycor()<-300):
            window.clear()
            window.bgcolor("lightgreen")
                        
            if (r_paddle.ycor()>300 or r_paddle.ycor()<-300):
                sam.write(f"CONGRATULATIONS!!!, {(users.l_name).capitalize()}",font=("Arial",25,"normal"),align="center")

            else:
                sam.write(f"CONGRATULATIONS!!!, {(users.r_name).capitalize()}",font=("Arial",25,"normal"),align="center")
            break


window.exitonclick()

