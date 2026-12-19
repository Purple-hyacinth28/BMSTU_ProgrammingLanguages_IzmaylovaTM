from ast_nodes import (Программа, Объявл, Присв, Если, Пока, Печать, Возврат,
                       Блок, БинОп, УнОп, Число, Строка, Имя)

TYPES = {"целое", "цел", "вещ", "вещественное", "строка"}
ASSIGN_OPS = ("=", "+=", "-=")
CMP_OPS = ("==", "!=", "<", ">", "<=", ">=")


class ParseError(Exception):
    def __init__(self, msg, tok):
        super().__init__(msg)
        self.msg, self.tok = msg, tok

    def where(self):
        return f"[{self.tok.line}:{self.tok.col}]"

    def __str__(self):
        return f"ParseError {self.where()}: {self.msg}"


class Parser:
    def __init__(self, toks):
        self.toks = toks
        self.pos = 0

    def peek(self, k=0):
        j = self.pos + k
        return self.toks[j] if j < len(self.toks) else self.toks[-1]

    def next(self):
        t = self.peek()
        if t.type != "EOF":
            self.pos += 1
        return t

    def match(self, kind, val=None):
        t = self.peek()
        if t.type == kind and (val is None or t.value == val):
            self.pos += 1
            return t
        return None

    def expect(self, kind, val=None):
        t = self.match(kind, val)
        if t is None:
            want = val if val is not None else kind
            raise ParseError(f"ожидалось {want}, получено {self.show(self.peek())}",
                             self.peek())
        return t

    @staticmethod
    def show(tok):
        return "конец файла" if tok.type == "EOF" else repr(tok.value)

    def is_op(self, val, k=0):
        t = self.peek(k)
        return t.type == "OP" and t.value == val

    @staticmethod
    def is_word(tok, val):
        return tok.type in ("KW", "ID") and tok.value == val

    def parse_program(self):
        self.expect("KW", "программа")
        name = None
        if self.peek().type == "ID" and self.is_op("{", 1):
            name = self.next().value
            self.expect("OP", "{")
            body = self.parse_statements()
            self.expect("OP", "}")
        else:
            body = self.parse_statements()
        t = self.peek()
        if not self.is_word(t, "конец"):
            raise ParseError(f"ожидалось 'конец', получено {self.show(t)}", t)
        self.pos += 1
        t = self.peek()
        if t.type != "EOF":
            raise ParseError(f"после 'конец' ожидался конец файла, получено {self.show(t)}", t)
        return Программа(name=name, body=body)

    def parse_statements(self):
        out = []
        while True:
            t = self.peek()
            if t.type == "EOF" or self.is_word(t, "конец"):
                break
            if t.type == "OP" and t.value == "}":
                break
            out.append(self.parse_statement())
        return out

    def parse_statement(self):
        t = self.peek()
        if t.type == "KW":
            if t.value == "если":
                return self.parse_if()
            if t.value == "пока":
                return self.parse_while()
            if t.value == "возврат":
                return self.parse_return()
        if t.type == "OP" and t.value == "{":
            return self.parse_block()
        if t.type == "ID":
            if t.value == "печать":
                return self.parse_print()
            if self.is_op(":", 1):
                return self.parse_decl()
            return self.parse_assign()
        raise ParseError(f"неожиданный токен {self.show(t)}", t)

    def parse_block(self):
        self.expect("OP", "{")
        body = self.parse_statements()
        self.expect("OP", "}")
        return Блок(body=body)

    def parse_decl(self):
        name = self.expect("ID")
        self.expect("OP", ":")
        t = self.peek()
        if t.type in ("ID", "KW") and t.value in TYPES:
            self.pos += 1
            typ = t.value
        else:
            raise ParseError(f"ожидался тип, получено {self.show(t)}", t)
        init = None
        if self.match("OP", "="):
            init = self.parse_expression()
        self.expect("OP", ";")
        return Объявл(name=name.value, typ=typ, init=init)

    def parse_assign(self):
        name = self.expect("ID")
        t = self.peek()
        if t.type == "OP" and t.value in ASSIGN_OPS:
            self.pos += 1
            expr = self.parse_expression()
            self.expect("OP", ";")
            return Присв(name=name.value, op=t.value, expr=expr)
        raise ParseError(f"ожидался оператор присваивания, получено {self.show(t)}", t)

    def parse_if(self):
        self.next()
        cond = self.parse_expression()
        self.expect("OP", "{")
        then = self.parse_statements()
        self.expect("OP", "}")
        els = None
        if self.match("KW", "иначе"):
            self.expect("OP", "{")
            els = self.parse_statements()
            self.expect("OP", "}")
        return Если(cond=cond, then=then, els=els)

    def parse_while(self):
        self.next()
        cond = self.parse_expression()
        self.expect("OP", "{")
        body = self.parse_statements()
        self.expect("OP", "}")
        return Пока(cond=cond, body=body)

    def parse_print(self):
        self.next()
        args = []
        if self.is_op("("):
            self.pos += 1
            args.append(self.parse_expression())
            while self.match("OP", ","):
                args.append(self.parse_expression())
            self.expect("OP", ")")
        self.expect("OP", ";")
        return Печать(args=args)

    def parse_return(self):
        self.next()
        expr = None
        if not self.is_op(";"):
            expr = self.parse_expression()
        self.expect("OP", ";")
        return Возврат(expr=expr)

    def parse_expression(self):
        return self.parse_or()

    def parse_or(self):
        node = self.parse_and()
        while self.is_op("||"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_and())
        return node

    def parse_and(self):
        node = self.parse_cmp()
        while self.is_op("&&"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_cmp())
        return node

    def parse_cmp(self):
        node = self.parse_sum()
        while self.peek().type == "OP" and self.peek().value in CMP_OPS:
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_sum())
        return node

    def parse_sum(self):
        node = self.parse_term()
        while self.peek().type == "OP" and self.peek().value in ("+", "-"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_term())
        return node

    def parse_term(self):
        node = self.parse_unary()
        while self.peek().type == "OP" and self.peek().value in ("*", "/", "%"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_unary())
        return node

    def parse_unary(self):
        t = self.peek()
        if t.type == "OP" and t.value in ("!", "-", "+"):
            self.pos += 1
            return УнОп(op=t.value, operand=self.parse_unary())
        return self.parse_primary()

    @staticmethod
    def int_value(text):
        low = text.lower()
        if low.startswith("0x"):
            return int(low, 16)
        if low.startswith("0b"):
            return int(low, 2)
        return int(text)

    def parse_primary(self):
        t = self.peek()
        if t.type == "INT":
            self.pos += 1
            return Число(value=self.int_value(t.value))
        if t.type == "FLOAT":
            self.pos += 1
            return Число(value=float(t.value))
        if t.type == "STR":
            self.pos += 1
            return Строка(value=t.value)
        if t.type == "ID":
            self.pos += 1
            return Имя(name=t.value)
        if t.type == "OP" and t.value == "(":
            self.pos += 1
            node = self.parse_expression()
            self.expect("OP", ")")
            return node
        raise ParseError(f"неожиданный токен {self.show(t)}", t)
