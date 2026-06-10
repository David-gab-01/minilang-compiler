from .ast_nodes import (
    AssignNode,
    BinOpNode,
    BlockNode,
    BoolNode,
    ForNode,
    IfNode,
    NumberNode,
    PrintNode,
    StringNode,
    UnaryNode,
    VarDeclNode,
    VarNode,
    WhileNode,
)
from .tokens import (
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


class ParseError(Exception):
    pass


class Parser:
    """Analise sintatica via recursive descent."""

    def __init__(self, tokens: list):
        self.tokens = tokens
        self.pos = 0

    def _cur(self) -> Token:
        return self.tokens[self.pos]

    def _eat(self, ttype, tval=None) -> Token:
        tok = self._cur()
        if tok.type != ttype:
            raise ParseError(
                f"[Linha {tok.line}] Esperado {ttype!r}, encontrado {tok.type!r} ({tok.value!r})"
            )
        if tval is not None and tok.value != tval:
            raise ParseError(f"[Linha {tok.line}] Esperado {tval!r}, encontrado {tok.value!r}")
        self.pos += 1
        return tok

    def parse(self) -> BlockNode:
        stmts = []
        while self._cur().type != TT_EOF:
            stmts.append(self._stmt())
        return BlockNode(stmts)

    def _stmt(self):
        tok = self._cur()
        if tok.type == TT_KW:
            match tok.value:
                case "var":
                    return self._var_decl()
                case "if":
                    return self._if_stmt()
                case "while":
                    return self._while_stmt()
                case "for":
                    return self._for_stmt()
                case "print":
                    return self._print_stmt()
        if tok.type == TT_IDENT:
            return self._assign_stmt()
        raise ParseError(f"[Linha {tok.line}] Declaracao inesperada: {tok.value!r}")

    def _var_decl(self):
        self._eat(TT_KW, "var")
        name = self._eat(TT_IDENT).value
        self._eat(TT_ASSIGN)
        val = self._expr()
        self._eat(TT_SEMI)
        return VarDeclNode(name, val)

    def _assign_stmt(self):
        tok = self._eat(TT_IDENT)
        self._eat(TT_ASSIGN)
        val = self._expr()
        self._eat(TT_SEMI)
        return AssignNode(tok.value, val, tok.line)

    def _if_stmt(self):
        self._eat(TT_KW, "if")
        self._eat(TT_LPAREN)
        cond = self._expr()
        self._eat(TT_RPAREN)
        tbody = self._block()
        fbody = None
        if self._cur().type == TT_KW and self._cur().value == "else":
            self._eat(TT_KW, "else")
            fbody = self._block()
        return IfNode(cond, tbody, fbody)

    def _while_stmt(self):
        self._eat(TT_KW, "while")
        self._eat(TT_LPAREN)
        cond = self._expr()
        self._eat(TT_RPAREN)
        body = self._block()
        return WhileNode(cond, body)

    def _for_stmt(self):
        self._eat(TT_KW, "for")
        self._eat(TT_LPAREN)

        if self._cur().type == TT_KW and self._cur().value == "var":
            self._eat(TT_KW, "var")
            name = self._eat(TT_IDENT).value
            self._eat(TT_ASSIGN)
            val = self._expr()
            self._eat(TT_SEMI)
            init = VarDeclNode(name, val)
        else:
            tok = self._eat(TT_IDENT)
            self._eat(TT_ASSIGN)
            val = self._expr()
            self._eat(TT_SEMI)
            init = AssignNode(tok.value, val, tok.line)

        cond = self._expr()
        self._eat(TT_SEMI)

        tok = self._eat(TT_IDENT)
        self._eat(TT_ASSIGN)
        val = self._expr()
        upd = AssignNode(tok.value, val, tok.line)

        self._eat(TT_RPAREN)
        body = self._block()
        return ForNode(init, cond, upd, body)

    def _print_stmt(self):
        self._eat(TT_KW, "print")
        self._eat(TT_LPAREN)
        expr = self._expr()
        self._eat(TT_RPAREN)
        self._eat(TT_SEMI)
        return PrintNode(expr)

    def _block(self):
        self._eat(TT_LBRACE)
        stmts = []
        while self._cur().type not in (TT_RBRACE, TT_EOF):
            stmts.append(self._stmt())
        self._eat(TT_RBRACE)
        return BlockNode(stmts)

    def _expr(self):
        return self._or_expr()

    def _or_expr(self):
        left = self._and_expr()
        while self._cur().type == TT_KW and self._cur().value == "or":
            self._eat(TT_KW, "or")
            left = BinOpNode(left, "or", self._and_expr())
        return left

    def _and_expr(self):
        left = self._not_expr()
        while self._cur().type == TT_KW and self._cur().value == "and":
            self._eat(TT_KW, "and")
            left = BinOpNode(left, "and", self._not_expr())
        return left

    def _not_expr(self):
        if self._cur().type == TT_KW and self._cur().value == "not":
            self._eat(TT_KW, "not")
            return UnaryNode("not", self._comparison())
        return self._comparison()

    def _comparison(self):
        left = self._additive()
        if self._cur().type in (TT_EQ, TT_NEQ, TT_LT, TT_GT, TT_LTE, TT_GTE):
            op = self._cur().value
            self.pos += 1
            left = BinOpNode(left, op, self._additive())
        return left

    def _additive(self):
        left = self._multiplicative()
        while self._cur().type in (TT_PLUS, TT_MINUS):
            op = self._cur().value
            self.pos += 1
            left = BinOpNode(left, op, self._multiplicative())
        return left

    def _multiplicative(self):
        left = self._unary()
        while self._cur().type in (TT_MUL, TT_DIV):
            op = self._cur().value
            self.pos += 1
            left = BinOpNode(left, op, self._unary())
        return left

    def _unary(self):
        if self._cur().type == TT_MINUS:
            self.pos += 1
            return UnaryNode("-", self._primary())
        return self._primary()

    def _primary(self):
        tok = self._cur()
        if tok.type == TT_INT:
            self.pos += 1
            return NumberNode(tok.value)
        if tok.type == TT_FLOAT:
            self.pos += 1
            return NumberNode(tok.value)
        if tok.type == TT_STRING:
            self.pos += 1
            return StringNode(tok.value)
        if tok.type == TT_KW and tok.value == "true":
            self.pos += 1
            return BoolNode(True)
        if tok.type == TT_KW and tok.value == "false":
            self.pos += 1
            return BoolNode(False)
        if tok.type == TT_IDENT:
            self.pos += 1
            return VarNode(tok.value, tok.line)
        if tok.type == TT_LPAREN:
            self._eat(TT_LPAREN)
            node = self._expr()
            self._eat(TT_RPAREN)
            return node
        raise ParseError(f"[Linha {tok.line}] Expressao inesperada: {tok.value!r}")
