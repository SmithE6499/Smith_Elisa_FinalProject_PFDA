import turtle
import time
import winsound

win = turtle.Screen()

win.title("𓆉Turtle Pong!𓆉")
win.bgcolor("black")
win.bgpic("turt.gif")
win.setup(width=800, height=600)

win.tracer(0)

#sound function JUMPSCARE
winsound.PlaySound("bgmusic.wav",winsound.SND_ASYNC)

#code for first paddle "a" 
paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.color("red")
paddle_a.shapesize(stretch_wid=6, stretch_len=1)
paddle_a.penup()
paddle_a.goto(-350, 0)

#paddle B creation
paddle_b = turtle.Turtle()
paddle_b.speed(1)
paddle_b.shape("square")
paddle_b.color("blue")
paddle_b.shapesize(stretch_wid=6, stretch_len=1)
paddle_b.penup()
paddle_b.goto(350, 0)

#ball code
ball = turtle.Turtle()
ball.speed(1)
ball.shape("turtle")
ball.color("green")
ball.penup()
ball.goto(0, 0)
ball.dx = 2
ball.dy = -2

#Function to move paddles
def paddle_a_up():
    y = paddle_a.ycor()
    y += 20
    paddle_a.sety(y)

def paddle_a_down():
    y = paddle_a.ycor()
    y -= 20
    paddle_a.sety(y)

def paddle_b_up():
    y = paddle_b.ycor()
    y += 20
    paddle_b.sety(y)

def paddle_b_down():
    y = paddle_b.ycor()
    y -= 20
    paddle_b.sety(y)

#keyboard bindings
win.listen()
win.onkeypress(paddle_a_up, "w")
win.onkeypress (paddle_a_down, "s")
win.onkeypress(paddle_b_up, "Up")
win.onkeypress(paddle_b_down, "Down") 

#Score variables
score_a = 0
score_b = 0

#Score Display
score_display = turtle.Turtle()
score_display.speed(0)
score_display.color("white")
score_display.penup()
score_display.hideturtle()
score_display.goto(0, 260)
score_display.write("Player A: 0 Player B: 0", align="center", font=("Courier", 24, "normal"))

#Update for scoring
def update_score():
    score_display.clear()
    score_display.write("Player A: {} Player B: {}".format(score_a, score_b), align="center", font=("Courier", 24, "normal"))

#Main game Function
def play():
    global score_a, score_b

    #move ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    #makes ball bounce of screen's edge
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1

    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1

        #Player A point score
        score_a += 1
        update_score()

    if ball.xcor() < -390:
        ball.goto(0,0)
        ball.dx *= -1

        #if player b scores
        score_b += 1
        update_score()

    #Accounting for collision so ball actually bounces back
    if (ball.dx > 0) and ( 350 > ball.xcor() > 340) and (paddle_b.ycor() + 50 > ball.ycor() > paddle_b.ycor() -50):
        #Change color of ball to show who touched last
        ball.color("blue")
        ball.dx *= -1

    elif (ball.dx < 0) and (-350< ball.xcor() < -340) and (paddle_a.ycor() + 50 > ball.ycor() > paddle_a.ycor() -50):
        #ditto last thing
        ball.color("red")
        ball.dx *= -1

    # Update the screen every 20 ms
    win.update()
    win.ontimer(play, 20)

# Start game
play()
turtle.done()

