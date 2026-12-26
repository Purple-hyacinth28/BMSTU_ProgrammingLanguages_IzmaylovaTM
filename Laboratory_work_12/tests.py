```python
# tests.py — самопроверка лабораторной работы №12

from parser import run as parse_source
from compiler import Compiler
from vm import run as run_vm
from contextlib import redirect_stdout
from io import StringIO


OK = 0
FAIL = 0


def execute(source):
    """Разбор, компиляция и выполнение программы."""
    ast, error = parse_source(source)

    if error is not None:
        raise error

    compiler = Compiler()
    compiler.compile_program(ast)

    output = StringIO()

    with redirect_stdout(output):
        variables = run_vm(compiler)

    return output.getvalue().strip(), variables, compiler


def check(number, condition, description):
    global OK, FAIL

    if condition:
        OK += 1
        print(f"[{number:02}] PASS: {description}")
    else:
        FAIL += 1
        print(f"[{number:02}] FAIL: {description}")


# 1. Простая арифметика
try:
    output, _, _ = execute(
        "программа Т { печать(2 + 3); } конец"
    )
    check(1, output == "5", "Сложение")
except Exception:
    check(1, False, "Сложение")


# 2. Вычитание
try:
    output, _, _ = execute(
        "программа Т { печать(8 - 3); } конец"
    )
    check(2, output == "5", "Вычитание")
except Exception:
    check(2, False, "Вычитание")


# 3. Умножение
try:
    output, _, _ = execute(
        "программа Т { печать(4 * 3); } конец"
    )
    check(3, output == "12", "Умножение")
except Exception:
    check(3, False, "Умножение")


# 4. Деление
try:
    output, _, _ = execute(
        "программа Т { печать(12 / 3); } конец"
    )
    check(4, output == "4.0", "Деление")
except Exception:
    check(4, False, "Деление")


# 5. Остаток от деления
try:
    output, _, _ = execute(
        "программа Т { печать(17 % 5); } конец"
    )
    check(5, output == "2", "Остаток от деления")
except Exception:
    check(5, False, "Остаток от деления")


# 6. Приоритет операций
try:
    output, _, _ = execute(
        "программа Т { печать(2 + 3 * 4); } конец"
    )
    check(6, output == "14", "Приоритет операций")
except Exception:
    check(6, False, "Приоритет операций")


# 7. Унарный минус
try:
    output, _, _ = execute(
        "программа Т { печать(-5); } конец"
    )
    check(7, output == "-5", "Унарный минус")
except Exception:
    check(7, False, "Унарный минус")

# 12. Несколько переменных
try:
    output, _, _ = execute(
        "программа Т { "
        "a : целое = 10; "
        "b : целое = 20; "
        "c : целое = a + b; "
        "печать(c); "
        "} конец"
    )
    check(12, output == "30", "Работа с переменными")
except Exception:
    check(12, False, "Работа с переменными")


# 13. Порядок операндов при вычитании
try:
    output, _, _ = execute(
        "программа Т { печать(10 - 3); } конец"
    )
    check(13, output == "7", "Порядок операндов SUB")
except Exception:
    check(13, False, "Порядок операндов SUB")


# 14. Порядок операндов при делении
try:
    output, _, _ = execute(
        "программа Т { печать(20 / 4); } конец"
    )
    check(14, output == "5.0", "Порядок операндов DIV")
except Exception:
    check(14, False, "Порядок операндов DIV")


# 15. Деление на ноль
try:
    execute(
        "программа Т { печать(10 / 0); } конец"
    )
    check(15, False, "Деление на ноль")
except ZeroDivisionError:
    check(15, True, "Деление на ноль")
except Exception:
    check(15, False, "Деление на ноль")


# 16. Чтение неинициализированной переменной
try:
    execute(
        "программа Т { "
        "x : целое; "
        "печать(x); "
        "} конец"
    )
    check(16, False, "Чтение неинициализированной переменной")
except RuntimeError:
    check(16, True, "Чтение неинициализированной переменной")
except Exception:
    check(16, False, "Чтение неинициализированной переменной")


# 17. Проверка инструкции HALT
try:
    compiler = Compiler()
    compiler.emit("LOAD_CONST", 0)
    compiler.consts.append(10)
    compiler.emit("HALT")

    run_vm(compiler)

    check(17, False, "Проверка пустого стека после HALT")
except RuntimeError:
    check(17, True, "Проверка пустого стека после HALT")
except Exception:
    check(17, False, "Проверка пустого стека после HALT")


# 18. Наличие HALT в конце программы
try:
    ast, error = parse_source(
        "программа Т { печать(1); } конец"
    )

    compiler = Compiler()
    compiler.compile_program(ast)

    check(
        18,
        compiler.code[-1].op == "HALT",
        "Завершение байткода инструкцией HALT"
    )
except Exception:
    check(18, False, "Завершение байткода инструкцией HALT")


print()
print(f"Итог: {OK}/{OK + FAIL}")
print(f"Ошибок: {FAIL}")

if FAIL:
    raise SystemExit(1)

print("Все тесты пройдены!")
```