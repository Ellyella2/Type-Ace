import turtle
import random

screen = turtle.Screen()
screen.setup(width=1000 , height=700)
screen.bgcolor("#0a0a0a")
screen.title("Live Growing Dense Fractal Tree")
screen.tracer(1)
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.left(90)
t.penup()
t.goto(0, -350)
t.pendown()

def grow_tree_step_by_step(branch_len,thickness):
    if branch_len < 6:
        t.color(random.choice("#27ae60","#2ecc71","#a2d149", "#155e37"))
        t.pensive(2)
        t.forward(branch_len)
        t.dot(random.randit(3,6))
        t.backword(branch_len)
        return
    
    if branch_len > 45:
        t.color("#5d4037")
    
        t.color("#8d6e63")
    t.pensive(thickness)

    t.forward(branch_len) 