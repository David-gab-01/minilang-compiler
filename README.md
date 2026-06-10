# MiniLang Compiler

MiniLang e um compilador/interpretador didatico escrito em Python. Ele executa uma linguagem simples com variaveis, impressoes, condicionais, lacos, numeros, strings, booleanos, comentarios e operadores aritmeticos/logicos.

Este projeto foi modularizado a partir de um arquivo unico funcional chamado `compiler.py`. A logica foi preservada e separada em modulos para facilitar leitura, manutencao e apresentacao.

## Estrutura

- `src/minilang/tokens.py`: tokens, palavras reservadas e classe `Token`.
- `src/minilang/lexer.py`: analise lexica.
- `src/minilang/ast_nodes.py`: nos da AST.
- `src/minilang/parser.py`: analise sintatica.
- `src/minilang/environment.py`: tabela de simbolos e escopos.
- `src/minilang/interpreter.py`: interpretador da AST.
- `src/minilang/runner.py`: pipeline `compile_and_run(source)`.
- `src/minilang/cli.py`: interface de linha de comando.
- `src/minilang/__main__.py`: ponto de entrada para `python -m minilang`.

## Sobre o `compiler.py` original

O arquivo `compiler.py` original pode ser mantido fora do pacote apenas como referencia historica da refatoracao. Ele nao e mais necessario para executar o projeto modular, porque o ponto de entrada atual esta em `src/minilang/__main__.py` e a CLI esta em `src/minilang/cli.py`.

## Instalar

Requer Python 3.10 ou superior.

```powershell
python -m pip install -e .
```

## Executar

Rodar o exemplo embutido:

```powershell
python -m minilang
```

Rodar um arquivo `.mini`:

```powershell
python -m minilang examples/exemplo_completo.mini
```

Tambem e possivel usar o script instalado:

```powershell
minilang examples/exemplo_if_else.mini
```

## Testar manualmente

```powershell
python -m minilang
python -m minilang examples/exemplo_completo.mini
python -m minilang examples/exemplo_if_else.mini
python -m minilang examples/exemplo_while.mini
python -m minilang examples/exemplo_for.mini
```

O arquivo `examples/exemplo_erro_sintatico.mini` contem um erro proposital para demonstrar a mensagem de erro do parser.
