# Roteiro de Apresentacao - MiniLang

## 1. Abertura

Apresentar o MiniLang como um compilador/interpretador didatico desenvolvido em Python para demonstrar as fases principais de processamento de uma linguagem.

## 2. Linguagem MiniLang

Mostrar os recursos suportados: `var`, `print`, `if/else`, `while`, `for`, booleanos `true/false`, operadores `and/or/not`, numeros inteiros, floats, strings, comentarios com `//` e operadores aritmeticos/relacionais.

## 3. Fase Lexica

Explicar que o lexer transforma texto em tokens. Dar exemplos: `var` vira palavra reservada, `10` vira inteiro, `"texto"` vira string, `<=` vira operador relacional.

## 4. Fase Sintatica

Explicar que o parser usa descida recursiva e constroi uma AST. Destacar a precedencia de operadores e a criacao dos nos como `IfNode`, `WhileNode`, `ForNode`, `PrintNode` e `BinOpNode`.

## 5. Interpretador

Explicar que o interpretador percorre a AST e executa os comandos. Mostrar o papel do `Environment` como tabela de simbolos com escopos encadeados.

## 6. Demonstracao

Rodar:

```powershell
python -m minilang examples/exemplo_completo.mini
```

Depois mostrar rapidamente os exemplos especificos de `if/else`, `while` e `for`.

## 7. Encerramento

Concluir destacando que a modularizacao facilita manutencao, leitura do codigo e evolucao futura da linguagem.
