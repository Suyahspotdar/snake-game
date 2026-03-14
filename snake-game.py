#importing libraries
import turtle
import random
import time

#creating turtle screen
screen = turtle.Screen()
screen.title('DATAFLAIR-SNAKE GAME')
screen.setup(width=700, height=700)
screen.tracer(0)
screen.bgcolor('turquoise')

#creating border
border = turtle.Turtle()
border.speed(5)
border.pensize(4)
border.penup()
border.goto(-310,250)
border.pendown()
border.color('black')

for i in range(2):
    border.forward(600)
    border.right(90)
    border.forward(500)
    border.right(90)

border.hideturtle()

#score
score = 0
delay = 0.1

#snake
snake = turtle.Turtle()
snake.speed(0)
snake.shape('square')
snake.color("black")
snake.penup()
snake.goto(0,0)
snake.direction = "stop"

#food
fruit = turtle.Turtle()
fruit.speed(0)
fruit.shape('circle')
fruit.color('red')
fruit.penup()
fruit.goto(30,30)

old_fruit=[]

#score display
scoring = turtle.Turtle()
scoring.speed(0)
scoring.color("black")
scoring.penup()
scoring.hideturtle()
scoring.goto(0,300)
scoring.write("Score: 0",align="center",font=("Courier",24,"bold"))

#movement functions
def snake_go_up():
    if snake.direction != "down":
        snake.direction = "up"

def snake_go_down():
    if snake.direction != "up":
        snake.direction = "down"

def snake_go_left():
    if snake.direction != "right":
        snake.direction = "left"

def snake_go_right():
    if snake.direction != "left":
        snake.direction = "right"

def snake_move():
    if snake.direction == "up":
        snake.sety(snake.ycor()+20)

    if snake.direction == "down":
        snake.sety(snake.ycor()-20)

    if snake.direction == "left":
        snake.setx(snake.xcor()-20)

    if snake.direction == "right":
        snake.setx(snake.xcor()+20)

#keyboard controls
screen.listen()
screen.onkeypress(snake_go_up,"Up")
screen.onkeypress(snake_go_down,"Down")
screen.onkeypress(snake_go_left,"Left")
screen.onkeypress(snake_go_right,"Right")

#game control
game_running = True

#main loop
while game_running:

    screen.update()

    #snake and fruit collision
    if snake.distance(fruit) < 20:
        x = random.randint(-290,270)
        y = random.randint(-240,240)
        fruit.goto(x,y)

        score += 1
        scoring.clear()
        scoring.write(f"Score: {score}",align="center",font=("Courier",24,"bold"))

        delay -= 0.001

        #create body
        new_fruit = turtle.Turtle()
        new_fruit.speed(0)
        new_fruit.shape('square')
        new_fruit.color('red')
        new_fruit.penup()
        old_fruit.append(new_fruit)

    #move body
    for index in range(len(old_fruit)-1,0,-1):
        x = old_fruit[index-1].xcor()
        y = old_fruit[index-1].ycor()
        old_fruit[index].goto(x,y)

    if len(old_fruit) > 0:
        x = snake.xcor()
        y = snake.ycor()
        old_fruit[0].goto(x,y)

    snake_move()

    #border collision
    if snake.xcor()>280 or snake.xcor()< -300 or snake.ycor()>240 or snake.ycor()<-240:
        game_running = False

    #self collision
    for body in old_fruit:
        if body.distance(snake) < 20:
            game_running = False

    time.sleep(delay)

#Game Over
scoring.goto(0,0)
scoring.write(f"GAME OVER\nScore: {score}",align="center",font=("Courier",30,"bold"))

turtle.done()