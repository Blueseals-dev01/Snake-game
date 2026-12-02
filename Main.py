# Snake game
# Author: Sam. M
# Date: 2/12/26
# Ver: 1.1

# Importing packages to make the game work
import turtle # Used to create the GUI
import random # Randomise fruit appearance
import time # For speed increase of snake

# Creating the screen
screen = turtle.Screen()
screen.setup(width=700, height=700)
screen.title("Year 10 Snake Demo")
screen.bgcolor("black")
screen.tracer(0)

# Create the boarder
turtle.speed(5)
turtle.pensize(4)
turtle.penup()
turtle.goto(-310, 250)
turtle.pendown()
turtle.color("blue")
turtle.forward(600)
turtle.right(90)
turtle.forward(500)
turtle.right(90)
turtle.forward(600)
turtle.right(90)
turtle.forward(500)
turtle.penup()
turtle.hideturtle() # Hides the pen that made the boarder

# Score
score = 0
delay = 0.1
high_score = 0

# Snake
snake = turtle.Turtle()
snake.speed()
snake.shape("square")
snake.color("green")
snake.penup()
snake.goto(0, 0)
snake.direction = "stop"

# Create the scoreboard at the top
scoring_high = turtle.Turtle()
scoring_high.speed(0)
scoring_high.color("white")
scoring_high.penup()
scoring_high.goto(0, 300)
scoring_high.write("High Score: ", align="center", font=("Courier", 24, "bold"))

# Define how the snake/player moves
def snake_go_up():
    if snake.direction != "down":
        snake.direction = "up"
def snake_go_down ():
    if snake.direction != "up":
        snake.direction = "down"
def snake_go_left ():
    if snake.direction != "right":
        snake.direction = "left"
def snake_go_right ():
     if snake.direction != "left":
            snake.direction = "right"

def snake_move():
        if snake.direction == "up":
            y = snake.ycor()
            snake.sety(y + 20)
        if snake.direction == "down":
            y = snake.ycor()
            snake.sety(y - 20)
        if snake.direction == "left":
             x = snake.ycor()
             snake.setx(x - 20)
        if snake.direction == "right":
             x = snake.xcor()
             snake.setx(x + 20)

# Keyboard binding. This binds our keys to our movement code.
screen.listen() # Checking for input
screen.onkeypress(snake_go_up, "Up") # This binds the up movement function to the up key
screen.listen()
screen.onkeypress(snake_go_down,"Down")
screen.listen()
screen.onkeypress(snake_go_left, "Left")
screen.listen()
screen.onkeypress(snake_go_right, "Right")





# Main game loop
while True:
    screen.update() # Keeps our game window open and refreshes the screen

    snake_move()

    # Snake border collisions
    if snake.xcor() > 280 or snake.xcor() < -300 or snake.ycor() > 240 or snake.ycor() < -240:
         time.sleep(1)
         screen.clear()
         screen.bgcolor("turquoise")
         scoring_high.goto(0,0)
         scoring_high.write(f"Game over \n Your score is {score}", align="center", font=("Courier", 30, "bold"))
         