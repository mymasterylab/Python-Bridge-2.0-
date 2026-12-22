import turtle

# STEP 1: Setup Screen & Player
win = turtle.Screen()
win.title("Lesson 11: Event-Driven Movement Lab")
win.bgcolor("#0f172a")
win.setup(width=500, height=500)

player = turtle.Turtle()
player.shape("turtle")
player.color("#38bdf8")
player.penup()
player.speed(0)

STEP = 20
BOUNDARY = 200

# STEP 2: Define Callback Functions with Boundary Clamping
def move_up():
    next_y = player.ycor() + STEP
    if next_y <= BOUNDARY:
        player.setheading(90)
        player.sety(next_y)

def move_down():
    next_y = player.ycor() - STEP
    if next_y >= -BOUNDARY:
        player.setheading(270)
        player.sety(next_y)

def move_left():
    next_x = player.xcor() - STEP
    if next_x >= -BOUNDARY:
        player.setheading(180)
        player.setx(next_x)

def move_right():
    next_x = player.xcor() + STEP
    if next_x <= BOUNDARY:
        player.setheading(0)
        player.setx(next_x)

# STEP 3: Bind Keyboard Events (NO parentheses on function names!)
win.listen()
win.onkey(move_up, "Up")
win.onkey(move_down, "Down")
win.onkey(move_left, "Left")
win.onkey(move_right, "Right")

turtle.done()