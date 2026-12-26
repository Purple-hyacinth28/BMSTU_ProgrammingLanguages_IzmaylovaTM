
# vm.py — стековая виртуальная машина

def run(compiler):
    """Исполняет скомпилированный байткод на стековой ВМ."""

    stack = []                       # стек вычислений
    variables = [None] * len(compiler.names)

    code = compiler.code
    ip = 0                           # instruction pointer

    while ip < len(code):
        instr = code[ip]
        ip += 1                      # следующая инструкция

        op, arg = instr.op, instr.arg

        if op == "LOAD_CONST":
            stack.append(compiler.consts[arg])

        elif op == "LOAD_VAR":
            value = variables[arg]

            if value is None:
                raise RuntimeError(
                    "Попытка чтения необъявленной "
                    "или неинициализированной переменной"
                )

            stack.append(value)

        elif op == "STORE_VAR":
            if not stack:
                raise RuntimeError("Стек вычислений пуст")

            variables[arg] = stack.pop()

        elif op in ("ADD", "SUB", "MUL", "DIV",
                    "MOD", "POW", "EQ", "LT"):

            if len(stack) < 2:
                raise RuntimeError(
                    "Недостаточно операндов в стеке"
                )

            right = stack.pop()      # правый операнд сверху
            left = stack.pop()       # левый операнд ниже

            if op == "ADD":
                result = left + right

            elif op == "SUB":
                result = left - right

            elif op == "MUL":
                result = left * right

            elif op == "DIV":
                result = left / right

            elif op == "MOD":
                result = left % right

            elif op == "POW":
                result = left ** right

            elif op == "EQ":
                result = left == right

            elif op == "LT":
                result = left < right

            stack.append(result)

        elif op == "UMINUS":
            if not stack:
                raise RuntimeError("Стек вычислений пуст")

            stack.append(-stack.pop())

        elif op == "JUMP_FWD":
            ip = arg

        elif op == "JUMP_IF_FALSE":
            if not stack:
                raise RuntimeError("Стек вычислений пуст")

            if not stack.pop():
                ip = arg

        elif op == "LOOP":
            ip = arg

        elif op == "PRINT":
            if not stack:
                raise RuntimeError("Стек вычислений пуст")

            print(stack.pop())

        elif op == "HALT":
            if stack:
                raise RuntimeError(
                    "Нарушен инвариант стека: "
                    f"после HALT осталось значений: {len(stack)}"
                )

            return variables

        else:
            raise RuntimeError(
                f"Неизвестная инструкция: {op}"
            )

    if stack:
        raise RuntimeError(
            f"После завершения программы стек не пуст: {stack}"
        )

    raise RuntimeError(
        "Байткод завершился без инструкции HALT"
    )
