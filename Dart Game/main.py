import time
import turtle
import random
balloons=[]
gamespeed=0.02
spawnintervel=2
lastspawntime=time.time()
dart=turtle.Turtle()
dart.color("red")
dart.shape("triangle")
dart.left(90)
dart.up()
dart.goto(0,-300)


screen=turtle.Screen()
screen.bgcolor("white")
screen.tracer(0)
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
    balloon=turtle.Turtle()
    balloon.up()
    balloon.shape("circle")
    balloon.color(random.choice(["red","blue","yellow"]))
    balloon.goto(random.randint(-350,350),random.randint(200,300))
    balloon.speed1=random.uniform(1,3)
    if random.random()<0.2:
        balloon.color("Black")
        balloon.bomb=True
    else:
        balloon.bomb=False
    balloons.append(balloon)
while True:
    screen.update()
    currenttime=time.time()
    if currenttime-lastspawntime>spawnintervel:
        spawn_balloon()
        lastspawntime=currenttime
    for balloon in balloons[:]:
        balloon.sety(balloon.ycor()-balloon.speed1)
        if balloon.ycor()<-300:
            balloons.remove(balloon)
            balloon.hideturtle()
        if dart.distance(balloon)<30:
            if balloon.bomb:
                print("gameover")
            else:

                balloon.hideturtle()
    time.sleep(gamespeed)
    


turtle.done()

