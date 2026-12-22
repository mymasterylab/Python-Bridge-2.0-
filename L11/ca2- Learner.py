import turtle

TILE_SIZE = 40
MAZE_MAP = [
    "XXXXXXXXX",
    "XP  X   X",
    "X X X X X",
    "X X   X X",
    "X XXX X X",
    "X     X X",
    "XXX XXX X",
    "X      GX",
    "XXXXXXXXX",
]

win = turtle.Screen()
win.title("Key-Bound Maze Escape")
win.bgcolor("#0f172a")
win.setup(width=460, height=460)
win.tracer(0)

walls = set()
goal_pos = (0, 0)
start_pos = (0, 0)

wall_pen = turtle.Turtle()
wall_pen.shape("square")
wall_pen.color("#475569")
wall_pen.shapesize(stretch_wid=1.9, stretch_len=1.9)
wall_pen.penup()

goal = turtle.Turtle()
goal.shape("square")
goal.color("#fbbf24")
goal.shapesize(stretch_wid=1.6, stretch_len=1.6)
goal.penup()

player = turtle.Turtle()
player.shape("circle")
player.color("#38bdf8")
player.shapesize(stretch_wid=1.3, stretch_len=1.3)
player.penup()

writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
writer.color("#34d399")

# Render maze from top-left to Turtle centered coordinates
offset_x = -((len(MAZE_MAP[0]) - 1) * TILE_SIZE) // 2
offset_y = ((len(MAZE_MAP) - 1) * TILE_SIZE) // 2

for row_idx, row in enumerate(MAZE_MAP):
    for col_idx, cell in enumerate(row):
        x = offset_x + col_idx * TILE_SIZE
        y = offset_y - row_idx * TILE_SIZE
        if cell == "X":
            wall_pen.goto(x, y)
            wall_pen.stamp()
            walls.add((x, y))
        elif cell == "P":
            start_pos = (x, y)
            player.goto(x, y)
        elif cell == "G":
            goal_pos = (x, y)
            goal.goto(x, y)

steps = 0
game_over = False

def attempt_move(dx, dy):
    global steps, game_over
    if game_over:
        return
    nx = int(round(player.xcor() + dx))
    ny = int(round(player.ycor() + dy))
    if (nx, ny) not in walls:
        player.goto(nx, ny)
        steps += 1
        if (nx, ny) == goal_pos:
            game_over = True
            writer.goto(0, 0)
            writer.write(f"YOU ESCAPED in {steps} steps!", align="center", font=("Arial", 20, "bold"))
    win.update()

win.listen()
win.onkey(lambda: attempt_move(0, TILE_SIZE), "Up")
win.onkey(lambda: attempt_move(0, -TILE_SIZE), "Down")
win.onkey(lambda: attempt_move(-TILE_SIZE, 0), "Left")
win.onkey(lambda: attempt_move(TILE_SIZE, 0), "Right")

win.update()
turtle.done()