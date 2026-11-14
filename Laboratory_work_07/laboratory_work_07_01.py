import turtle
from math import sqrt


def func(x):
    r = 2
    if -10 <= x <= -6:
        y = 2-sqrt(r ** 2 - (x + 8) ** 2)
    elif -6 <= x <= -4:
        y = 2
    elif -4 <= x <= 2:
        k = (-1 - 2) / (2 - (-4))
        y = k * x
    elif 2 <= x <= 4:
        k = (-1 - 1) / (2 - 4)
        b = 1 - k * 4
        y = k * x + b
    if x < -10 or x > 4:
        print("Вышли за пределы определения функции")
        return None
    else:
        return y

aX = [-12, 6]
aY = [-2, 4]

Dx = 800
Dy = int(Dx / ((aX[1] - aX[0]) / (aY[1] - aY[0])))
turtle.setup(Dx, Dy)
turtle.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])
turtle.pu()
turtle.goto(aX[0], 0)
turtle.pd()
turtle.goto(aX[1], 0)
t = turtle.Turtle()
t.shape("arrow")
t.stamp()
turtle.goto(0, 0)
turtle.done()