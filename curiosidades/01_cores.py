"""
Curiosidades — cores no terminal

Como executar:
  python 01_cores.py
"""

NORMAL = "\033[0m"
NEGRITO = "\033[1m"
VERMELHO = "\033[31m"
VERDE = "\033[32m"
AMARELO = "\033[33m"


def colorir(texto, cor):
    return f"{cor}{texto}{NORMAL}"


print(colorir("Aprovado", VERDE))
print(colorir("Recuperação", AMARELO))
print(colorir("Reprovado", VERMELHO))
print(colorir("Atenção!", NEGRITO + VERMELHO))


# --- Experimento ---------------------------------------------------
# 1. Tire o NORMAL de dentro de colorir() e rode.
#
# 2. Procure o código do azul e acrescente uma constante.
