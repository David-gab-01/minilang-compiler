class RuntimeError_(Exception):
    pass


class Environment:
    """Tabela de simbolos com escopo lexico encadeado."""

    def __init__(self, parent=None):
        self._vars = {}
        self._parent = parent

    def define(self, name: str, value):
        self._vars[name] = value

    def get(self, name: str, line=None):
        if name in self._vars:
            return self._vars[name]
        if self._parent:
            return self._parent.get(name, line)
        raise RuntimeError_(f"[Linha {line}] Variavel nao declarada: {name!r}")

    def set(self, name: str, value, line=None):
        if name in self._vars:
            self._vars[name] = value
        elif self._parent and self._parent._has(name):
            self._parent.set(name, value, line)
        else:
            raise RuntimeError_(f"[Linha {line}] Variavel nao declarada: {name!r}")

    def _has(self, name: str) -> bool:
        return name in self._vars or (bool(self._parent) and self._parent._has(name))
