import sys

from .interpreter import Interpreter, RuntimeError_
from .lexer import Lexer, LexerError
from .parser import ParseError, Parser


def compile_and_run(source: str):
    """Executa as fases lexica, sintatica e de interpretacao."""
    try:
        tokens = Lexer(source).tokenize()
        ast = Parser(tokens).parse()
        Interpreter().run(ast)
    except (LexerError, ParseError, RuntimeError_) as e:
        print(f"\n[ERRO] {e}", file=sys.stderr)
        sys.exit(1)
