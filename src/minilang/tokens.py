TT_INT = "INT"
TT_FLOAT = "FLOAT"
TT_STRING = "STRING"
TT_IDENT = "IDENT"
TT_KW = "KW"
TT_PLUS = "PLUS"
TT_MINUS = "MINUS"
TT_MUL = "MUL"
TT_DIV = "DIV"
TT_ASSIGN = "ASSIGN"
TT_EQ = "EQ"
TT_NEQ = "NEQ"
TT_LT = "LT"
TT_GT = "GT"
TT_LTE = "LTE"
TT_GTE = "GTE"
TT_LPAREN = "LPAREN"
TT_RPAREN = "RPAREN"
TT_LBRACE = "LBRACE"
TT_RBRACE = "RBRACE"
TT_SEMI = "SEMI"
TT_EOF = "EOF"

KEYWORDS = {
    "var",
    "if",
    "else",
    "while",
    "for",
    "print",
    "true",
    "false",
    "and",
    "or",
    "not",
}


class Token:
    """Unidade lexica com tipo, valor e numero de linha."""

    def __init__(self, type_, value=None, line=1):
        self.type = type_
        self.value = value
        self.line = line

    def __repr__(self):
        return f"Token({self.type}, {self.value!r}, L{self.line})"
