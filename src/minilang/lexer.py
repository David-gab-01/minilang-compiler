from .tokens import (
    KEYWORDS,
    TT_ASSIGN,
    TT_DIV,
    TT_EOF,
    TT_EQ,
    TT_FLOAT,
    TT_GT,
    TT_GTE,
    TT_IDENT,
    TT_INT,
    TT_KW,
    TT_LBRACE,
    TT_LPAREN,
    TT_LT,
    TT_LTE,
    TT_MINUS,
    TT_MUL,
    TT_NEQ,
    TT_PLUS,
    TT_RBRACE,
    TT_RPAREN,
    TT_SEMI,
    TT_STRING,
    Token,
)


class LexerError(Exception):
    pass


class Lexer:
    """Analise lexica: percorre o texto e produz tokens."""

    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1

    def _peek(self, offset: int = 0):
        idx = self.pos + offset
        return self.source[idx] if idx < len(self.source) else None

    def _advance(self) -> str:
        ch = self.source[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line += 1
        return ch

    def _error(self, msg: str):
        raise LexerError(f"[Linha {self.line}] Erro lexico: {msg}")

    def tokenize(self) -> list:
        tokens = []
        while self.pos < len(self.source):
            ch = self._peek()

            if ch in " \t\r\n":
                self._advance()
            elif ch == "/" and self._peek(1) == "/":
                while self._peek() and self._peek() != "\n":
                    self._advance()
            elif ch.isdigit():
                tokens.append(self._read_number())
            elif ch == '"':
                tokens.append(self._read_string())
            elif ch.isalpha() or ch == "_":
                tokens.append(self._read_ident())
            else:
                tokens.append(self._read_symbol())

        tokens.append(Token(TT_EOF, None, self.line))
        return tokens

    def _read_number(self) -> Token:
        num = ""
        is_float = False
        while self._peek() and (self._peek().isdigit() or self._peek() == "."):
            if self._peek() == ".":
                if is_float:
                    self._error("Numero mal formado (dois pontos decimais)")
                is_float = True
            num += self._advance()
        value = float(num) if is_float else int(num)
        return Token(TT_FLOAT if is_float else TT_INT, value, self.line)

    def _read_string(self) -> Token:
        line = self.line
        self._advance()
        s = ""
        while self._peek() and self._peek() != '"':
            if self._peek() == "\n":
                self._error("String nao terminada (quebra de linha inesperada)")
            if self._peek() == "\\":
                self._advance()
                esc = self._advance()
                s += {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(esc, esc)
            else:
                s += self._advance()
        if not self._peek():
            self._error("String nao terminada (fim do arquivo)")
        self._advance()
        return Token(TT_STRING, s, line)

    def _read_ident(self) -> Token:
        ident = ""
        while self._peek() and (self._peek().isalnum() or self._peek() == "_"):
            ident += self._advance()
        ttype = TT_KW if ident in KEYWORDS else TT_IDENT
        return Token(ttype, ident, self.line)

    def _read_symbol(self) -> Token:
        ch = self._peek()
        ln = self.line
        nxt = self._peek(1)
        two = ch + (nxt or "")

        two_map = {"==": TT_EQ, "!=": TT_NEQ, "<=": TT_LTE, ">=": TT_GTE}
        one_map = {
            "+": TT_PLUS,
            "-": TT_MINUS,
            "*": TT_MUL,
            "/": TT_DIV,
            "=": TT_ASSIGN,
            "<": TT_LT,
            ">": TT_GT,
            "(": TT_LPAREN,
            ")": TT_RPAREN,
            "{": TT_LBRACE,
            "}": TT_RBRACE,
            ";": TT_SEMI,
        }

        if two in two_map:
            self._advance()
            self._advance()
            return Token(two_map[two], two, ln)
        if ch in one_map:
            self._advance()
            return Token(one_map[ch], ch, ln)
        self._error(f"Caractere desconhecido: {ch!r}")
