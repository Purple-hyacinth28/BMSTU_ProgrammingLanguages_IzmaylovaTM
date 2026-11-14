import tkinter as tk
from tkinter import Canvas
from tkinter.messagebox import *

def Draw(event):
    cv.delete("all")
    tk.GetData()
    tk.plotXY()
    # Fdraw(Sin2xDevx, 'blue')
    # Fdraw(Sin2xOnX, 'red')
    print('Рисуем')

def Fdraw(func, color):
    Lxy = func() # Значения функции в ед. пользователя
    Lpix = []
    # Значения функции в пикселах
    for xy in Lxy:
        x = Kx * (xy[0] - Xmin)
    if xy[1] != None:
        y = maxY - Ky * (xy[1] - Ymin)
    else:
    y = 0
    Lpix.append((x,y))
    cv.create_line(Lpix, fill = color)

def Final(event):
    tk.window_deleted()

def showXY(event):
    global ID1, ID2
    x = event.x; y = event.y
    ent0.delete(0,tk.END)
    ent1.delete(0,tk.END)
    ent0.insert(0, str(round(Xmin + x/Kx, 2)))
    ent1.insert(0, str(round(Ymin + (maxY - y)/Ky, 2)))
    cv.delete(ID1)
    cv.delete(ID2)
    ID1 = cv.create_line(0,y,maxX,y, dash = (3,5))
    ID2 = cv.create_line(x,0,x,maxY, dash = (3,5))

def window_deleted():
    if tk.askyesno("Выход", "Завершить работу?"):
        window.destroy()

window = tk.Tk()
window.title("Лабораторная работа")


window.resizable(False, False)
k = 0.75
maxX = window.winfo_screenmmwidth() * k
maxY = window.winfo_screenheight() * k

cv =  Canvas(window, width=maxX, height=maxY, bg='white')
cv.grid(row = 0, columnspan = 9)
cv.bind('<Button-1>', showXY)

Xmin = -10.0; Xmax = 10.0
Ymin = -5.0; Ymax = 5.0
Xmid = 0; Ymid = 0

dY = 1.0
dX = 1.0
ID1 = 0; ID2 = 0

Kx = maxX / abs((Xmax - Xmin))
Ky = maxY / abs((Ymax - Ymin))
#
lba0 = tk.Label(window, text = "X:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba0.grid(row = 1, column = 0, sticky='e')
ent0 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent0.grid(row = 1, column = 1, sticky='w')
ent0.insert(0, 0)

lba1 = tk.Label(window, text = "Y:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba1.grid(row = 2, column = 0, sticky='e')
ent1 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent1.grid(row = 2, column = 1, sticky='w')
ent1.insert(0, 0)

lba2 = tk.Label(window, text = "Xmin:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba2.grid(row = 1, column = 2, sticky='e')
ent2 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent2.grid(row = 1, column = 3)
ent2.insert(0, Xmin)
lba3 = tk.Label(window, text = "Xmax:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba3.grid(row = 1, column = 4, sticky='e')
ent3 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent3.grid(row = 1, column = 5)
ent3.insert(0, Xmax)
lba4 = tk.Label(window, text = "Ymin:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba4.grid(row = 2, column = 2, sticky='e')
ent4 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent4.grid(row = 2, column = 3)
ent4.insert(0, Ymin)
lba5 = tk.Label(window, text = "Ymax:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba5.grid(row = 2, column = 4, sticky='e')
ent5 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent5.grid(row = 2, column = 5)
ent5.insert(0, Ymax)
lba6 = tk.Label(window, text = "Шаг меток:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba6.grid(row = 1, column = 6, sticky='e')
ent6 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent6.grid(row = 1, column = 7)
ent6.insert(0, dX)
lba7 = tk.Label(window, text = "Смещение:", width = 10,
             fg = "blue", font = "Ubutu, 12")
lba7.grid(row = 2, column = 6, sticky='e')
ent7 = tk.Entry(window, width = 5, font = "Ubuntu, 12")
ent7.grid(row = 2, column = 7)
ent7.insert(0, dY)
btn1 = tk.Button(window, width = 20, bg = "#ccc",
              text = "Рисовать")
btn1.grid(row = 1, column = 8)
btn1.bind("<Button-1>", Draw)
btn2 = tk.Button(window, width = 20, bg = "#ccc",
              text = "Выход")
btn2.grid(row = 2, column = 8)
btn2.bind("<Button-1>", Final)
window.mainloop()
