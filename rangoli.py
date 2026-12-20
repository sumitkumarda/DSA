
import turtle
import random

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

colors = ["red", "yellow", "cyan", "magenta",
          "lime", "orange", "white", "blue"]

for i in range(100):
    t.penup()
    t.goto(random.randint(-300, 300),
           random.randint(-250, 250))

    t.dot(random.randint(10, 30),
          random.choice(colors))

turtle.done()
