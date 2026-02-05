import turtle
import math

screen = turtle.Screen()
screen.bgcolor('black')
screen.setup(800, 600)
screen.tracer(0)
turtles = []
colors = ['pink', 'cyan', 'yellow', 'lime']
frame = 0

for i in range(12 * 8):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    turtles.append(t)

def draw_frame():
    global frame
    screen.tracer(0)
    idx = 0
    for i in range(12):
        angle = i * math.pi / 6 + frame * 0.05
        color = colors[i % len(colors)]
        for j in range(8):
            radius = 50 + j * 40
            x = math.cos(angle) * radius
            y = math.sin(angle) * radius
            t = turtles[idx]
            t.clear()
            t.goto(x, y)
            t.setheading(0)
            t.color(color)
            t.pendown()
            for _ in range(6):
                t.forward(20 + j * 5)
                t.left(60)
            t.penup()
            idx += 1
    screen.update()
    frame += 1
    screen.ontimer(draw_frame, 15)

draw_frame()
screen.exitonclick()