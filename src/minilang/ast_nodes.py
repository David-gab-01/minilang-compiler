class NumberNode:
    def __init__(self, v):
        self.value = v


class StringNode:
    def __init__(self, v):
        self.value = v


class BoolNode:
    def __init__(self, v):
        self.value = v


class VarNode:
    def __init__(self, name, line):
        self.name = name
        self.line = line


class BinOpNode:
    def __init__(self, l, op, r):
        self.left = l
        self.op = op
        self.right = r


class UnaryNode:
    def __init__(self, op, operand):
        self.op = op
        self.operand = operand


class VarDeclNode:
    def __init__(self, name, val):
        self.name = name
        self.value = val


class AssignNode:
    def __init__(self, name, val, line):
        self.name = name
        self.value = val
        self.line = line


class IfNode:
    def __init__(self, cond, tb, fb):
        self.cond = cond
        self.tbody = tb
        self.fbody = fb


class WhileNode:
    def __init__(self, cond, body):
        self.cond = cond
        self.body = body


class ForNode:
    def __init__(self, init, cond, upd, body):
        self.init = init
        self.cond = cond
        self.upd = upd
        self.body = body


class PrintNode:
    def __init__(self, expr):
        self.expr = expr


class BlockNode:
    def __init__(self, stmts):
        self.stmts = stmts
