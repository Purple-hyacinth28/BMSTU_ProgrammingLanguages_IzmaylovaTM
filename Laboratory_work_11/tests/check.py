# check.py — самопроверка (18 проверок), включая вариант №10
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lexer import tokenize, LexError
from parser import run
from tokens import EOF

passed = 0
failed = 0


def check(number, condition, name):
    global passed, failed
    if condition:
        print(f"[OK]   {number}: {name}")
        passed += 1
    else:
        print(f"[FAIL] {number}: {name}")
        failed += 1


# 1. Простейшая корректная программа.
tree, err = run("программа A { } конец")
check(1, tree is not None and err is None, "пустая программа")

# 2. Считывание имени программы.
check(2, tree is not None and tree.name == "A", "имя программы")

# 3. Разбор объявления.
tree, err = run("программа A { x: целое; } конец")
check(3, tree is not None and tree.body[0].kind == "Объявл", "объявление")

# 4. Имя переменной.
check(4, tree is not None and tree.body[0].name == "x", "имя переменной")

# 5. Тип переменной.
check(5, tree is not None and tree.body[0].typ == "целое", "тип переменной")

# 6. Инициализация.
tree, err = run("программа A { x: целое = 12; } конец")
check(6, tree is not None and tree.body[0].init.value == 12, "инициализация")

# 7. Присваивание.
tree, err = run("программа A { x = 2; } конец")
check(7, tree is not None and tree.body[0].kind == "Присв", "присваивание")

# 8. Приоритет умножения над сложением.
tree, err = run("программа A { x = 2 + 3 * 4; } конец")
expr = tree.body[0].expr if tree else None
check(8, expr is not None and expr.op == "+" and expr.r.op == "*",
      "приоритет арифметических операций")

# 9. Конечный токен EOF.
check(9, tokenize("x")[-1].kind == EOF, "конечный токен EOF")

# 10. Индивидуальное задание: «пока с телом».
src = "программа T { пока i < 5 { i += 1; } } конец"
tree, err = run(src)
e = tree.body[0] if tree else None
check(10, e and e.kind == "Пока" and len(e.body) == 1, "пока с телом")

# 11. Оператор печати без аргументов.
tree, err = run("программа A { печать; } конец")
check(11, tree is not None and tree.body[0].kind == "Печать"
      and len(tree.body[0].args) == 0, "печать без аргументов")

# 12. Оператор печати с аргументом.
tree, err = run('программа A { печать("тест"); } конец')
check(12, tree is not None and tree.body[0].kind == "Печать"
      and len(tree.body[0].args) == 1, "печать с аргументом")

# 13. Условный оператор.
tree, err = run("программа A { если x < 2 { x = 2; } } конец")
check(13, tree is not None and tree.body[0].kind == "Если", "оператор если")

# 14. Ветка иначе.
tree, err = run("программа A { если x < 2 { } иначе { } } конец")
check(14, tree is not None and tree.body[0].els == [], "ветка иначе")

# 15. Возврат без выражения.
tree, err = run("программа A { возврат; } конец")
check(15, tree is not None and tree.body[0].kind == "Возврат"
      and tree.body[0].expr is None, "возврат без выражения")

# 16. Скобки в выражении.
tree, err = run("программа A { x = (2 + 3) * 4; } конец")
check(16, tree is not None and tree.body[0].expr.op == "*",
      "скобки в выражении")

# 17. Ошибка при незакрытой программе.
tree, err = run("программа A { x = 1; ")
check(17, tree is None and err is not None, "обнаружение синтаксической ошибки")

# 18. Ошибка лексического анализа.
try:
    tokenize("программа A { @ } конец")
    lex_error = False
except LexError:
    lex_error = True
check(18, lex_error, "обнаружение лексической ошибки")

print(f"\\nИтого: {passed} пройдено, {failed} ошибок.")
raise SystemExit(1 if failed else 0)
