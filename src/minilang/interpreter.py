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
from .environment import Environment, RuntimeError_


class Interpreter:
    """Executa a AST percorrendo-a recursivamente."""

    def __init__(self):
        self.global_env = Environment()

    def run(self, node, env=None):
        if env is None:
            env = self.global_env
        return self._exec(node, env)

    def _exec(self, node, env):
        if isinstance(node, NumberNode):
            return node.value
        if isinstance(node, StringNode):
            return node.value
        if isinstance(node, BoolNode):
            return node.value

        if isinstance(node, VarNode):
            return env.get(node.name, node.line)

        if isinstance(node, BinOpNode):
            return self._binop(node, env)

        if isinstance(node, UnaryNode):
            val = self._exec(node.operand, env)
            if node.op == "-":
                if not isinstance(val, (int, float)):
                    raise RuntimeError_("Negacao unaria so funciona em numeros")
                return -val
            if node.op == "not":
                return not bool(val)

        if isinstance(node, VarDeclNode):
            val = self._exec(node.value, env)
            env.define(node.name, val)
            return val

        if isinstance(node, AssignNode):
            val = self._exec(node.value, env)
            env.set(node.name, val, node.line)
            return val

        if isinstance(node, BlockNode):
            child = Environment(parent=env)
            result = None
            for stmt in node.stmts:
                result = self._exec(stmt, child)
            return result

        if isinstance(node, IfNode):
            if bool(self._exec(node.cond, env)):
                return self._exec(node.tbody, env)
            if node.fbody:
                return self._exec(node.fbody, env)
            return None

        if isinstance(node, WhileNode):
            result = None
            while bool(self._exec(node.cond, env)):
                result = self._exec(node.body, env)
            return result

        if isinstance(node, ForNode):
            loop_env = Environment(parent=env)
            self._exec(node.init, loop_env)
            result = None
            while bool(self._exec(node.cond, loop_env)):
                result = self._exec(node.body, loop_env)
                self._exec(node.upd, loop_env)
            return result

        if isinstance(node, PrintNode):
            val = self._exec(node.expr, env)
            print(self._fmt(val))
            return val

        raise RuntimeError_(f"No de AST desconhecido: {type(node).__name__}")

    def _binop(self, node, env):
        left = self._exec(node.left, env)
        right = self._exec(node.right, env)
        op = node.op

        if op == "+":
            if isinstance(left, str) or isinstance(right, str):
                return self._fmt(left) + self._fmt(right)
            return left + right
        if op == "-":
            return left - right
        if op == "*":
            return left * right
        if op == "/":
            if right == 0:
                raise RuntimeError_("Divisao por zero!")
            return left / right
        if op == "==":
            return left == right
        if op == "!=":
            return left != right
        if op == "<":
            return left < right
        if op == ">":
            return left > right
        if op == "<=":
            return left <= right
        if op == ">=":
            return left >= right
        if op == "and":
            return bool(left) and bool(right)
        if op == "or":
            return bool(left) or bool(right)
        raise RuntimeError_(f"Operador desconhecido: {op!r}")

    @staticmethod
    def _fmt(val) -> str:
        if isinstance(val, bool):
            return "true" if val else "false"
        if isinstance(val, float) and val == int(val):
            return str(int(val))
        return str(val)
