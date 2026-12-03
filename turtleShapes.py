import turtle
import time

def square(t):
    for i in range(4):
        t.right(90)
        t.forward(100)

def circle(t):
  for i in range(1,2000):
     t.right(1)
     t.forward(1)


t = turtle.Turtle()
t.speed(8)
t.shape("turtle")
square(t)
circle(t)

time.sleep(200)