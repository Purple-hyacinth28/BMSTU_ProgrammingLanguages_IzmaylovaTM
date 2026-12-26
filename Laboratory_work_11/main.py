# main.py — запуск разбора и печать дерева

import argparse
from pathlib import Path
from parser import run


def dump(node, indent=0):
    pad = "   " * indent
    kind = node.kind

    if kind == "Программа":
        print(f"{pad}Программа[{node.name}]")
        for child in node.body:
            dump(child, indent + 1)
    elif kind == "Объявл":
        print(f"{pad}Объявл[{node.name}: {node.typ}]")
        if node.init is not None:
            dump(node.init, indent + 1)
    elif kind == "Присв":
        print(f"{pad}Присв[{node.name} {node.op}]")
        dump(node.expr, indent + 1)
    elif kind == "Если":
        print(f"{pad}Если")
        dump(node.cond, indent + 1)
        print(f"{pad}   Тогда")
        for child in node.then:
            dump(child, indent + 2)
        if node.els is not None:
            print(f"{pad}   Иначе")
            for child in node.els:
                dump(child, indent + 2)
    elif kind == "Пока":
        print(f"{pad}Пока")
        dump(node.cond, indent + 1)
        for child in node.body:
            dump(child, indent + 1)
    elif kind == "Блок":
        print(f"{pad}Блок")
        for child in node.body:
            dump(child, indent + 1)
    elif kind == "Печать":
        print(f"{pad}Печать")
        for child in node.args:
            dump(child, indent + 1)
    elif kind == "Возврат":
        print(f"{pad}Возврат")
        if node.expr is not None:
            dump(node.expr, indent + 1)
    elif kind == "БинОп":
        print(f"{pad}БинОп[{node.op}]")
        dump(node.l, indent + 1)
        dump(node.r, indent + 1)
    elif kind == "УнОп":
        print(f"{pad}УнОп[{node.op}]")
        dump(node.operand, indent + 1)
    elif kind == "Число":
        print(f"{pad}Число[{node.value}]")
    elif kind == "Строка":
        print(f"{pad}Строка[{node.value}]")
    elif kind == "Имя":
        print(f"{pad}Имя[{node.name}]")


def main():
    argp = argparse.ArgumentParser(description="Парсер языка Бауманец")
    argp.add_argument("source", nargs="?", default="tests/example.src")
    args = argp.parse_args()

    try:
        source = Path(args.source).read_text(encoding="utf-8")
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        return 1

    tree, error = run(source)
    if error is not None:
        print(error)
        return 1

    dump(tree)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
