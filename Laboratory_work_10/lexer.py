KEYWORDS = {"если", "иначе", "пока", "возврат", "функция",
            "истина", "ложь", "программа", "целое", "счет", "печать", "конец"}
SINGLE = set("+-*/%=<>!(){}[],;.:")
DOUBLE = {"==", "!=", "<=", ">=", "+=", "-=", "&&", "||", "++"}

class Lexer:
    def __init__(self, source: str):
        self.src = source #текс
        self.pos = 0  # индекс текущего символа
        self.line = 1
        self.col = 1 #столбец

    def advance(self) -> str: #возвращает текущий символ и сдвигает позицию на 1 шаг
        ch = self.src[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        return ch

    def peek(self, offset: int = 0) -> str: #функция просмотра символа вперед
        i = self.pos + offset
        return self.src[i] if i < len(self.src) else ""

    def read_operator(self) -> Token:
        line, col = self.line, self.col
        one = self.advance()
        two = one + self.peek()
        if two in DOUBLE:# сначала пробуем двухсимвольный оператор
            self.advance()
            return Token("OP", two, line, col)
        return Token("OP", one, line, col)

    def tokenize(self) -> list[Token]:
        tokens = []
        while self.pos < len(self.src):
            ch = self.peek()
            if ch.isspace(): #если символ пробел
                self.advance()
            elif ch == "/" and self.peek(1) == "/":
                self.skip_line_comment()
            elif ch == "/" and self.peek(1) == "*":
                self.skip_block_comment()
            elif ch.isdigit() or (ch == "." and self.peek(1).isdigit()):
                tokens.append(self.read_number())
            elif ch.isalpha() or ch == "_":
                tokens.append(self.read_identifier())
            elif ch == '"':
                tokens.append(self.read_string())
            elif ch in SINGLE:
                tokens.append(self.read_operator())
            else:
                raise LexError(f"недопустимый символ {ch!r}",
                                self.line, self.col)
        tokens.append(Token("EOF", "", self.line, self.col))
        return tokens







KEY_WORDS = ["программа", "целое", "счет", "пока", "если", "печать", "иначе", "конец"]
SINGLE = [":", "(", ")", "{", "}", "=", "%", ";", "<"]
DOUBLE = ["==", "+="]

class lexer:
    def __init__(self, text):
        self.text = text
        self.cur_symbol = 0 #текущая позиция
        self.cur_string = 1
        self.cur_column = 1

    def ch_symbol(self):
        char = self.text[self.cur_symbol]
        self.is_new_string(char)
        if self.cur_symbol == len(self.text)
            return char
        return char

    def new_string(self, char):
        if char == "\n":
            self.cur_string += 1
            self.cur_column = 1
        else:
            self.cur_column += 1
        self.cur_symbol += 1

    def print_cur_statsu(self, char):
        print(char, )





    # def ch_string(self):
    #     self.cur_string += 1
    #
    # def ch_column(self):
    #     self.cur_column += 1

