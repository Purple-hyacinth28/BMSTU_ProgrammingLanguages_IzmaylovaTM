
# compiler.py — компилятор AST в стековый байткод

from dataclasses import dataclass


@dataclass
class Instruction:
    op: str
    arg: int | None = None


class Compiler:
    """Компилирует AST в байткод стековой ВМ.

    Инвариант: после компиляции любого узла-выражения
    на стеке вычислений остаётся ровно одно значение.
    """

    def __init__(self) -> None:
        self.code: list[Instruction] = []
        self.consts: list = []
        self.names: dict[str, int] = {}

    def emit(self, op: str, arg: int | None = None) -> int:
        """Добавляет инструкцию и возвращает её индекс."""
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def const_index(self, value) -> int:
        """Получает индекс константы в пуле."""
        if value not in self.consts:
            self.consts.append(value)
        return self.consts.index(value)

    def var_index(self, name: str) -> int:
        """Получает индекс переменной."""
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    # ---------- Компиляция выражений ----------

    def compile_expr(self, node) -> None:
        kind = type(node).__name__

        if kind == "Число":
            self.emit("LOAD_CONST", self.const_index(node.value))

        elif kind == "Имя":
            self.emit("LOAD_VAR", self.var_index(node.name))

        elif kind == "БинОп":
            # Сначала левый, затем правый операнд.
            self.compile_expr(node.l)
            self.compile_expr(node.r)

            operations = {
                "+": "ADD",
                "-": "SUB",
                "*": "MUL",
                "/": "DIV",

                # Индивидуальный вариант №10
                "%": "MOD",
                "**": "POW"
            }

            if node.op not in operations:
                raise TypeError(
                    f"Неизвестный оператор: {node.op}"
                )

            self.emit(operations[node.op])

        elif kind == "УнОп":
            self.compile_expr(node.operand)

            if node.op == "-":
                self.emit("UMINUS")

            elif node.op == "+":
                pass

            else:
                raise TypeError(
                    f"Неизвестный унарный оператор: {node.op}"
                )

        else:
            raise TypeError(
                f"Неизвестный узел выражения: {node!r}"
            )

    # ---------- Компиляция операторов ----------

    def compile_stmt(self, node) -> None:
        kind = type(node).__name__

        if kind == "Программа":
            for stmt in node.body:
                self.compile_stmt(stmt)

        elif kind == "Блок":
            for stmt in node.body:
                self.compile_stmt(stmt)

        elif kind == "Объявл":
            if node.init is not None:
                self.compile_expr(node.init)
                self.emit(
                    "STORE_VAR",
                    self.var_index(node.name)
                )
            else:
                self.var_index(node.name)

        elif kind == "Присв":
            self.compile_expr(node.expr)
            self.emit(
                "STORE_VAR",
                self.var_index(node.name)
            )

        elif kind == "Печать":
            for expr in node.args:
                self.compile_expr(expr)
                self.emit("PRINT")

        elif kind == "Если":
            # Если условие ложно — перейти к else.
            self.compile_expr(node.cond)
            patch_then = self.emit("JUMP_IF_FALSE")

            for stmt in node.then:
                self.compile_stmt(stmt)

            if node.els is not None:
                patch_end = self.emit("JUMP_FWD")

                # Патч первого перехода.
                self.code[patch_then].arg = len(self.code)

                for stmt in node.els:
                    self.compile_stmt(stmt)

                # Патч перехода через else.
                self.code[patch_end].arg = len(self.code)

            else:
                self.code[patch_then].arg = len(self.code)

        elif kind == "Пока":
            # Адрес начала цикла.
            loop_start = len(self.code)

            self.compile_expr(node.cond)
            patch_exit = self.emit("JUMP_IF_FALSE")

            for stmt in node.body:
                self.compile_stmt(stmt)

            self.emit("LOOP", loop_start)

            # Переход после завершения цикла.
            self.code[patch_exit].arg = len(self.code)

        else:
            raise TypeError(
                f"Неизвестный оператор: {node!r}"
            )

    # ---------- Компиляция программы ----------

    def compile_program(self, program):
        self.compile_stmt(program)
        self.emit("HALT")
        return self
