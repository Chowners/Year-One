import turtle
import time
import random

t = turtle.Turtle()
t.speed(8)
t.pensize(5)
turtle.colormode(255)

def y():
    for i in range(70, 20, -10):
        t.pencolor(65,105,225)
        t.left(50)
        t.forward(i)
        t.backward(i)
        t.right(100)
        t.forward(i)
        t.backward(i)
        t.left(50)
        t.forward(i)
    t.backward(350)

t.left(90)
t.forward(100)
for p in range(1, 9):
    y()
    t.right(45)
    t.forward(100)

time.sleep(10)