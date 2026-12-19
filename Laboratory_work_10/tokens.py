from dataclasses import dataclass
@dataclass
class Token:
    type: str
    value: str
    line: int
    col: int
    # KW, ID, INT, FLOAT, STR, OP, SEP, EOF
    # исходный текст лексемы
    # номер строки (с 1)
    # номер столбца (с 1)
    def __repr__(self) -> str:
        return f"{self.type}({self.value!r}) [{self.line}:{self.col}]"
#все сделано до конца