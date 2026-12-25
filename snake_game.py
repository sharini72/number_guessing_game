
import turtle
import random

# Create game window
window = turtle.Screen()
window.title("Snake Game 🐍")
window.bgcolor("#1E1E2E")
window.setup(width=600, height=600)
window.tracer(0)

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#50FA7B")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("#FF5555")
food.penup()
food.goto(0, 100)

# Snake body
segments = []

# Score
score = 0
high_score = 0

# Display score
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)

def show_score():
    pen.clear()
    pen.write(
        "Score: {}   High Score: {}".format(score, high_score),
        align="center",
        font=("Arial", 18, "bold")
    )

show_score()

# Movement functions
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)

    if head.direction == "down":
        head.sety(head.ycor() - 20)

    if head.direction == "left":
        head.setx(head.xcor() - 20)

    if head.direction == "right":
        head.setx(head.xcor() + 20)

# Place food in a free position
def create_food():
    while True:
        x = random.randrange(-280, 281, 20)
        y = random.randrange(-280, 261, 20)

        position = (x, y)

        if position != tuple(head.position()):
            if all(position != tuple(part.position()) for part in segments):
                food.goto(x, y)
                break

# Reset game
def restart_game():
    global score

    head.goto(0, 0)
    head.direction = "stop"

    for part in segments:
        part.hideturtle()

    segments.clear()

    score = 0
    create_food()
    show_score()

# Game over message
game_over = False

message = turtle.Turtle()
message.speed(0)
message.color("#FF5555")
message.penup()
message.hideturtle()

def end_game():
    global game_over

    game_over = True
    head.direction = "stop"

    message.clear()
    message.goto(0, 40)
    message.write(
        "GAME OVER!",
        align="center",
        font=("Arial", 28, "bold")
    )

    message.goto(0, 0)
    message.color("white")
    message.write(
        "Final Score: {}".format(score),
        align="center",
        font=("Arial", 18, "normal")
    )

    message.goto(0, -45)
    message.write(
        "Press R to Restart",
        align="center",
        font=("Arial", 16, "normal")
    )

# Keyboard controls
window.listen()

window.onkeypress(go_up, "Up")
window.onkeypress(go_down, "Down")
window.onkeypress(go_left, "Left")
window.onkeypress(go_right, "Right")

# Restart control
def restart():
    global game_over

    if game_over:
        message.clear()
        message.color("#FF5555")
        restart_game()
        game_over = False

window.onkeypress(restart, "r")
window.onkeypress(restart, "R")

# Main game loop
def game_loop():

    global score, high_score

    if not game_over:

        # Move body segments
        for i in range(len(segments) - 1, 0, -1):
            x = segments[i - 1].xcor()
            y = segments[i - 1].ycor()
            segments[i].goto(x, y)

        if len(segments) > 0:
            segments[0].goto(head.xcor(), head.ycor())

        # Move snake
        move()

        # Wall collision
        if (head.xcor() > 280 or head.xcor() < -280 or
                head.ycor() > 280 or head.ycor() < -280):
            end_game()

        # Self collision
        for part in segments:
            if head.distance(part) < 10:
                end_game()
                break

        # Food collision
        if not game_over and head.distance(food) < 15:

            new_part = turtle.Turtle()
            new_part.speed(0)
            new_part.shape("square")
            new_part.color("#8BE9FD")
            new_part.penup()

            segments.append(new_part)

            score += 1

            if score > high_score:
                high_score = score

            show_score()
            create_food()

    window.update()

    window.ontimer(game_loop, 100)

game_loop()

window.mainloop()
