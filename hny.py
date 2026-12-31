import turtle
import random
import math
import time

screen = turtle.Screen()
screen.setup(900, 650)
screen.bgcolor("#050018")
screen.title("Happy New Year 2027 🎆")
screen.tracer(0)

# Background stars
stars = turtle.Turtle()
stars.hideturtle()
stars.penup()

for i in range(120):
    x = random.randint(-440, 440)
    y = random.randint(-310, 310)
    stars.goto(x, y)
    stars.dot(random.randint(2, 4), "white")

# Heading
title = turtle.Turtle()
title.hideturtle()
title.penup()
title.goto(0, 245)
title.color("#FFD700")
title.write(
    "HAPPY NEW YEAR",
    align="center",
    font=("Arial", 34, "bold")
)

year = turtle.Turtle()
year.hideturtle()
year.penup()
year.goto(0, 185)
year.color("#FF33CC")
year.write(
    "2027",
    align="center",
    font=("Arial", 55, "bold")
)

# Wishes
wish = turtle.Turtle()
wish.hideturtle()
wish.penup()
wish.color("cyan")

wishes = [
    "May your dreams come true! 💖",
    "Wishing you 365 days of happiness! ✨",
    "New Year, New Hopes, New Beginnings! 🌟",
    "May success follow you everywhere! 🎯",
    "Stay Happy, Stay Blessed! ❤️",
    "Lots of Love and Happiness! 💕",
    "May 2027 bring endless joy! 🎉"
]

# Fireworks particles
colors = [
    "red", "yellow", "cyan", "magenta",
    "orange", "lime", "white", "hot pink"
]

particles = []

for i in range(160):
    p = turtle.Turtle()
    p.hideturtle()
    p.penup()
    particles.append(p)

# Firework animation
for round_no in range(35):

    cx = random.randint(-350, 350)
    cy = random.randint(-100, 150)
    color = random.choice(colors)

    # Rocket
    rocket = turtle.Turtle()
    rocket.hideturtle()
    rocket.penup()
    rocket.goto(cx, -280)

    for y in range(-280, cy, 15):
        rocket.clear()
        rocket.goto(cx, y)
        rocket.dot(7, "white")
        screen.update()
        time.sleep(0.008)

    rocket.clear()

    # Explosion
    for i in range(160):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2, 8)

        dx = math.cos(angle) * speed
        dy = math.sin(angle) * speed

        particles[i].goto(cx, cy)
        particles[i].color(random.choice(colors))
        particles[i].dot(random.randint(3, 7))

        particles[i].dx = dx
        particles[i].dy = dy

    # Particle movement
    for frame in range(35):
        for p in particles:
            x, y = p.position()

            p.clear()
            p.goto(x + p.dx, y + p.dy)
            p.dy -= 0.12
            p.dot(4)

        screen.update()
        time.sleep(0.015)

    # New wishes
    wish.clear()
    wish.goto(0, -240)
    wish.color(random.choice(colors))
    wish.write(
        random.choice(wishes),
        align="center",
        font=("Arial", 17, "bold")
    )

    screen.update()

# Final message
wish.clear()
wish.goto(0, -245)
wish.color("#FFD700")
wish.write(
    "HAPPY NEW YEAR 2027 ❤️",
    align="center",
    font=("Arial", 22, "bold")
)

screen.update()
turtle.done()