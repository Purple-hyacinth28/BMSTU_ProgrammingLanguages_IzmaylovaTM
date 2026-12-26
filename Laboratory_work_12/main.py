
# main.py — запуск компилятора и виртуальной машины

from parser import run as parse_source
from compiler import Compiler
from vm import run as run_vm
from disasm import disasm


def compile_source(source):
    """Преобразует исходный текст в байткод."""

    ast, error = parse_source(source)

    if error is not None:
        raise error

    compiler = Compiler()
    compiler.compile_program(ast)

    return compiler


def main():
    print("Стековая виртуальная машина")
    print("Введите программу.")
    print("Для завершения ввода нажмите Ctrl+D (Linux/macOS) или Ctrl+Z (Windows).")

    lines = []

    try:
        while True:
            lines.append(input())
    except EOFError:
        pass

    source = "\n".join(lines)

    if not source.strip():
        print("Программа не введена.")
        return

    try:
        compiler = compile_source(source)

        print("\nБайткод:")
        print(disasm(compiler))

        print("\nРезультат выполнения:")
        run_vm(compiler)

    except Exception as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
