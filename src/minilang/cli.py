import sys

from .runner import compile_and_run


EXEMPLO = """\
// Demonstracao completa - MiniLang

// 1. Variaveis e aritmetica
var a = 10;
var b = 3;
print("=== Aritmetica ===");
print("a + b = " + (a + b));
print("a * b = " + (a * b));
print("a / b = " + (a / b));

// 2. Condicional if / else
print("=== Condicional ===");
if (a > b) {
    print("a e maior que b");
} else {
    print("b e maior ou igual a a");
}

var nota = 75;
if (nota >= 70) {
    print("Resultado: Aprovado");
} else {
    print("Resultado: Reprovado");
}

// 3. Loop while - contagem regressiva
print("=== Loop while ===");
var n = 5;
while (n > 0) {
    print(n);
    n = n - 1;
}
print("Fim!");

// 4. Loop for - tabuada do 4
print("=== Loop for - tabuada do 4 ===");
for (var i = 1; i <= 10; i = i + 1) {
    print("4 x " + i + " = " + (4 * i));
}

// 5. Soma de 1 a 100 (Formula de Gauss: resultado esperado = 5050)
var soma = 0;
for (var k = 1; k <= 100; k = k + 1) {
    soma = soma + k;
}
print("=== Soma de 1 a 100 ===");
print("Resultado: " + soma);
"""


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    if argv:
        path = argv[0]
        try:
            with open(path, encoding="utf-8") as f:
                source = f.read()
        except FileNotFoundError:
            print(f"Arquivo nao encontrado: {path!r}", file=sys.stderr)
            sys.exit(1)
        print(f"Executando: {path}\n{'-' * 40}")
        compile_and_run(source)
    else:
        print(f"Executando programa de exemplo embutido\n{'-' * 40}")
        compile_and_run(EXEMPLO)
