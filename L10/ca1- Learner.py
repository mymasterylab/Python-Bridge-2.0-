import turtle
import time

# STEP 1: Configure the Canvas & Turtle Pen
screen = turtle.Screen()
screen.title("Lesson 10: Geometric Polygon & Mandala Lab")
screen.bgcolor("#0f172a")

pen = turtle.Turtle()
pen.shape("turtle")
pen.speed(0)
pen.pensize(2)

# STEP 2: Reusable Polygon Function using 360 / sides Math
def draw_polygon(sides, side_length, pen_color):
    pen.color(pen_color)
    turn_angle = 360 / sides
    for _ in range(sides):
        pen.forward(side_length)
        pen.right(turn_angle)

# STEP 3: Nested Mandala Loop with Paced Delay
colors = ["#38bdf8", "#34d399", "#f472b6", "#fbbf24"]
total_petals = 24

for i in range(total_petals):
    current_color = colors[i % len(colors)]
    draw_polygon(6, 90, current_color)
    pen.right(360 / total_petals)
    time.sleep(0.05)

pen.hideturtle()
turtle.done()