import turtle
import time

win = turtle.Screen()

win.title("You win!")
win.bgcolor("black")
win.setup(width=800, height=600)

win.tracer(0)

#code for first paddle "a" 
paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.color("white")
paddle_a.shapesize(stretch_wid=6, stretch_len=1)
paddle_a.penup()
paddle_a.goto(-350, 0)

#paddle B creation
paddle_b = turtle. Turtle()
paddle_b.speed(1)
paddle_b. shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=6, stretch_len=1)
paddle_b.penup()
paddle_b.goto(350, 0)

#ball code
ball = turtle. Turtle()
ball. speed(1)
ball. shape("square")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = 2
ball.dy = -2

#functions to move paddles