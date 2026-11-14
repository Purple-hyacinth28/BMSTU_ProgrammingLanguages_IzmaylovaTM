from math import sin, pi, tan
from random import randint


def massiv_sosed(a, i, j, n):
    b = []
    if n - 1 >= i - 1 >= 0 and  n - 1 >= j - 1 >= 0:
        b.append(a[i - 1][j - 1])
    if n - 1 >= i - 1 >= 0 and  n - 1 >= j >= 0:
        b.append(a[i - 1][j])
    if n - 1 >= i - 1 >= 0 and  n - 1 >= j + 1 >= 0:
        b.append(a[i - 1][j + 1])
    if n - 1 >= i >= 0 and  n - 1 >= j - 1 >= 0:
        b.append(a[i][j - 1])
    if n - 1 >= i >= 0 and  n - 1 >= j + 1 >= 0:
        b.append(a[i][j + 1])
    if n - 1 >= i + 1 >= 0 and  n - 1 >= j - 1 >= 0:
        b.append(a[i + 1][j - 1])
    if n - 1 >= i + 1 >= 0 and  n - 1 >= j >= 0:
        b.append(a[i + 1][j])
    if n - 1 >= i + 1 >= 0 and  n - 1 >= j + 1 >= 0:
        b.append(a[i + 1][j + 1])
    return b

def summa_abs(a, n):
    summa = 0
    for i in range(n):
        for j in range(n):
            if i < j:
                summa += abs(a[i][j])
    return summa

def count_minors(a, n):
    count_minim = 0
    for i in range(n):
        for j in range(n):
            b =  massiv_sosed(a, i, j, n)
            flag = 1
            for k in b:
                if a[i][j] >= k:
                    flag = 0
                    break
            if flag:
                count_minim += 1
    return count_minim


with open("text.txt", "r") as file, open("write.txt", "w") as wr:
    read = [float(x.strip()) for x in file.readlines()]
    a = read[0]
    x = read[1]
    z1 = sin(pi / 2 + 3 * a) / (1 - sin(3 * a - pi))
    z2 = 1 / tan(5 / 4 * pi + 3 / 2 * a)
    wr.write("Номер 1\n")
    wr.write(f"{a:.2f} {x:.2f} {z1:.4f}\n")
    wr.write(f"{x:.2f} {z2:.4f}\n")

    #номер4
    wr.write("Номер 4\n")
    n = int(read[2])
    if n > 30:
        n = 30
    a = [randint(-50, 50) for i in range(n)]
    min1 = a[0]
    wr.write("Начальное состояние массива\n")
    for i in a:
        wr.write(f"{str(i)} ")
    wr.write("\n")
    for i in a:
        if abs(i) < abs(min1):
            min1 = i
    wr.write(f"Минимальный по модулю элемент: {min1}\n")
    summa = 0
    if 0 in a:
        index_1 = a.index(0)
        summa = sum([abs(i) for i in a[index_1:]])
    wr.write(f"Суммв элементов, которые идут после первого элемента равного нулю {summa}\n")
    a_chet = a[::2]
    a_nechet = a[1::2]
    a1 = a_chet
    a1.extend(a_nechet)
    wr.write("Преобразованный массив\n")
    for i in a1:
        wr.write(f"{str(i)} ")
    wr.write("\n")

    #номер 5
    wr.write("Номер 5\n")
    n = int(read[3])
    a = [[randint(-10, 10)for i in range(n)]for i in range(n)]
    wr.write("Массив\n")
    for i in range(n):
        for j in range(n):
            wr.write(f"{a[i][j]} ")
        wr.write("\n")
    wr.write("\n")
    count_minim = count_minors(a, n)
    wr.write("Количесвто локальных минимумов: ")
    wr.write(f"{count_minim}\n")
    sum = summa_abs(a, n)
    wr.write("Сумма элементов над главной диагональю\n")
    wr.write(str(sum))

#задание сделано до конца