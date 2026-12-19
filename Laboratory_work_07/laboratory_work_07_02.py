import turtle as tr
from math import cos, sin, pi, ceil, floor
from random import uniform

R = 4
A = 8
B = 3
NMAX = 10000


def Hit(x, y):
    if 0 <= x <= A and 0 <= y <= B and x ** 2 + y ** 2 >= R ** 2:
        return 1
    if -A <= x <= 0 and -B <= y <= 0 and x ** 2 + y ** 2 <= R ** 2:
        return 1
    return 0


def WindowSize(aX, aY, k=0.85):
    cv = tr.Screen().getcanvas()
    sw = cv.winfo_screenwidth()
    sh = cv.winfo_screenheight()
    ratio = (aX[1] - aX[0]) / (aY[1] - aY[0])
    w = sw * k
    h = w / ratio
    if h > sh * k:
        h = sh * k
        w = h * ratio
    return int(w), int(h)


def Init(aX, aY, title):
    w, h = WindowSize(aX, aY)
    tr.setup(w, h)
    tr.reset()
    tr.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])
    tr.title(title)
    tr.ht()
    tr.tracer(0, 0)


def Axis(aX, aY, ax="X"):
    tr.up()
    if ax == "X":
        tr.goto(aX[0], 0)
        tr.down()
        tr.goto(aX[1], 0)
    else:
        tr.goto(0, aY[0])
        tr.down()
        tr.goto(0, aY[1])
    tr.up()


def Mark(aX, aY, step, ax="X"):
    xs = aX[1] - aX[0]
    ys = aY[1] - aY[0]
    a, b = (aX if ax == "X" else aY)
    tr.up()
    for k in range(ceil(a / step - 1e-9), floor(b / step + 1e-9) + 1):
        t = k * step
        if ax == "X":
            tr.goto(t, 0)
            tr.down()
            tr.goto(t, 0.015 * ys)
            tr.up()
            tr.goto(t, -0.05 * ys)
            tr.write("{0:g}".format(t), align="center")
        else:
            tr.goto(0, t)
            tr.down()
            tr.goto(0.015 * xs, t)
            tr.up()
            tr.goto(-0.008 * xs, t - 0.015 * ys)
            tr.write("{0:g}".format(t), align="right")
        tr.up()


def Arrow(aX, aY, ax="X"):
    xs = aX[1] - aX[0]
    ys = aY[1] - aY[0]
    tr.up()
    if ax == "X":
        b = aX[1]
        pts = [(b, 0), (b - 0.03 * xs, 0.01 * ys), (b - 0.03 * xs, -0.01 * ys), (b, 0)]
        label = (b - 0.02 * xs, -0.1 * ys)
    else:
        b = aY[1]
        pts = [(0, b), (0.01 * xs, b - 0.03 * ys), (-0.01 * xs, b - 0.03 * ys), (0, b)]
        label = (0.02 * xs, b - 0.07 * ys)
    tr.goto(pts[0])
    tr.begin_fill()
    tr.down()
    for p in pts[1:]:
        tr.goto(p)
    tr.end_fill()
    tr.up()
    tr.goto(label)
    tr.write(ax, font=("Arial", 14, "bold"))


def DrawAxes(aX, aY, stepX, stepY):
    tr.color("blue")
    tr.width(2)
    Axis(aX, aY, "X")
    Axis(aX, aY, "Y")
    Mark(aX, aY, stepX, "X")
    Mark(aX, aY, stepY, "Y")
    Arrow(aX, aY, "X")
    Arrow(aX, aY, "Y")


def Title(aX, aY, text):
    tr.up()
    tr.color("black")
    tr.goto(aX[0] + 0.02 * (aX[1] - aX[0]), aY[1] - 0.07 * (aY[1] - aY[0]))
    tr.write(text, font=("Arial", 13, "bold"))


def main():
    aX = [-9, 9]
    aY = [-4.5, 4.5]
    Init(aX, aY, "Lab_7 variant 10 task 2")
    DrawAxes(aX, aY, 1, 1)
    Title(aX, aY, "Задание 2. Метод Монте-Карло, площадь закрашенной области (вариант 10)")

    tr.color("black")
    tr.width(1)
    tr.up()
    tr.goto(-A, -B)
    tr.down()
    for p in [(A, -B), (A, B), (-A, B), (-A, -B)]:
        tr.goto(p)
    tr.up()
    tr.goto(R, 0)
    tr.down()
    for k in range(1, 361):
        tr.goto(R * cos(k * pi / 180), R * sin(k * pi / 180))
    tr.up()

    mfun = 0
    tr.up()
    for n in range(NMAX):
        x = uniform(-A, A)
        y = uniform(-B, B)
        tr.goto(x, y)
        if Hit(x, y):
            tr.dot(3, "green")
            mfun += 1
        else:
            tr.dot(3, "#ffccff")

    S = (2 * A) * (2 * B)
    Sf = S * mfun / NMAX
    Sreal = A * B
    Er = abs(Sf - Sreal) / Sreal * 100

    msg = "N = {0}   Nf = {1}   Sf = {2:.2f}   S = {3:.2f}   Er = {4:.2f}%".format(
        NMAX, mfun, Sf, Sreal, Er)
    tr.color("blue")
    tr.goto(aX[0] + 0.02 * (aX[1] - aX[0]), aY[0] + 0.03 * (aY[1] - aY[0]))
    tr.write(msg, font=("Arial", 12, "bold"))
    print(msg)


if __name__ == "__main__":
    main()
    tr.mainloop()
#все сделано до конца