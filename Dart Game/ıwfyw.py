import time
import turtle
import random
balloons=[]
gamespeed=0.02

dart=turtle.Turtle()
dart.color("red")
dart.shape("triangle")
dart.left(90)
dart.up()
dart.goto(0,-300)


screen=turtle.Screen()
screen.bgcolor("white")
def moveleft():
    x=dart.xcor()-30
    if x>-390:
        dart.setx(x)

def moveright():
    x=dart.xcor()+30
    if x<390:
        dart.setx(x)
screen.listen()
screen.onkey(moveleft,"a")
screen.onkey(moveright,"d")

def spawn_balloon():
    balloon = turtle.Turtle()
    balloon.up()
    balloon.shape("circle")
    balloon.color(random.choice(["red","blue","yellow"]))
    balloon.goto(random.randint(-350,350), random.randint(200,300))
    balloon.fall_speed = random.uniform(3,5)   # FIXED
    balloons.append(balloon)

while True:
    spawn_balloon()
    for balloon in balloons[:]:   # FIXED
        balloon.sety(balloon.ycor() - balloon.fall_speed)
        
        if balloon.ycor() < -300:
            balloons.remove(balloon)
            balloon.hideturtle()
        
        if dart.distance(balloon) < 30:
            balloons.remove(balloon)
            balloon.hideturtle()

    time.sleep(0.01)



turtle.done()

