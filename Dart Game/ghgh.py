import time
import turtle
import random

# ----- Setup -----
screen = turtle.Screen()
screen.setup(width=800, height=700)
screen.title("Dart vs Balloons")
screen.bgcolor("white")
screen.tracer(0)   # we'll manually update each frame

# Player dart
dart = turtle.Turtle()
dart.color("red")
dart.shape("triangle")
dart.left(90)
dart.penup()
dart.goto(0, -300)

# Controls
def moveleft():
    x = dart.xcor() - 30
    if x > -380:
        dart.setx(x)

def moveright():
    x = dart.xcor() + 30
    if x < 380:
        dart.setx(x)

screen.listen()
screen.onkey(moveleft, "a")
screen.onkey(moveright, "d")
screen.onkey(moveleft, "A")   # uppercase also
screen.onkey(moveright, "D")

# Balloon storage
balloons = []

def spawn_balloon():
    b = turtle.Turtle()
    b.hideturtle()
    b.penup()
    b.shape("circle")
    b.color(random.choice(["red", "blue", "yellow"]))
    b.goto(random.randint(-350, 350), random.randint(200, 300))
    # custom attribute name so we don't override turtle.speed()
    b.fall_speed = random.uniform(1.0, 3.0)
    b.showturtle()
    balloons.append(b)

# Main loop parameters
spawn_interval = 0.5   # seconds between spawns
last_spawn_time = time.time()
frame_delay = 0.02     # seconds per frame (50 FPS)
collision_distance = 25

# Optional: score
score = 0
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.goto(-380, 320)
score_writer.write(f"Score: {score}", font=("Arial", 16, "normal"))

def update_score():
    score_writer.clear()
    score_writer.write(f"Score: {score}", font=("Arial", 16, "normal"))

# Game loop
try:
    while True:
        now = time.time()

        # spawn balloons at interval
        if now - last_spawn_time >= spawn_interval:
            spawn_balloon()
            last_spawn_time = now

        # move balloons (iterate over a copy to allow removing)
        for b in balloons[:]:
            b.sety(b.ycor() - b.fall_speed)

            # remove if off-screen
            if b.ycor() < -350:
                try:
                    balloons.remove(b)
                except ValueError:
                    pass
                b.hideturtle()
                b.clear()
                continue

            # collision with dart
            if dart.distance(b) < collision_distance:
                # update score
                score += 1
                update_score()

                # hide and remove balloon
                b.hideturtle()
                try:
                    balloons.remove(b)
                except ValueError:
                    pass
                b.clear()
                continue

        screen.update()
        time.sleep(frame_delay)

except turtle.Terminator:
    # Happens if the window is closed
    pass
except KeyboardInterrupt:
    # allow graceful exit if running from terminal
    pass
