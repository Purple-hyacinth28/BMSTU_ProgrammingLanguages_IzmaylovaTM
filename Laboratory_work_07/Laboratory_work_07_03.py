import turtle as tr
from math import ceil, floor

EPS = 1e-3


def Arth(x):
    if abs(x) >= 1:
        return None
    t = x
    s = x
    n = 0
    while True:
        n += 1
        t *= x * x
        a = t / (2 * n + 1)
        s += a
        if abs(a) < EPS:
            break
    return s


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


def Plot(fun, x0, x1, n, color, width=3):
    tr.color(color)
    tr.width(width)
    tr.up()
    dx = (x1 - x0) / n
    for i in range(n + 1):
        x = x0 + i * dx
        y = fun(x)
        if y is None:
            tr.up()
            continue
        tr.goto(x, y)
        tr.down()
    tr.up()


def main():
    aX = [-1.5, 1.5]
    aY = [-3, 3]
    Init(aX, aY, "Lab_7 variant 10 task 3")
    DrawAxes(aX, aY, 0.5, 1)
    Title(aX, aY, "Задание 3. y(x) = Arth(x) = сумма x^(2n+1)/(2n+1), |x| < 1, eps = 0.001")

    tr.color("gray")
    tr.width(1)
    for xv in (-1, 1):
        tr.up()
        tr.goto(xv, aY[0])
        tr.down()
        tr.goto(xv, aY[1])
    tr.up()
    Plot(Arth, -0.99, 0.99, 1000, "green")


if __name__ == "__main__":
    main()
    tr.mainloop()
#все сделано до конца