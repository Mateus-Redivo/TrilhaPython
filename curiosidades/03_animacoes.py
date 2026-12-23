"""
Curiosidades — animações simples

Como executar:
  python 03_animacoes.py
"""

import time

LARGURA = 20


def digitar(texto):
    for letra in texto:
        # flush mostra a letra na hora, sem esperar a linha acabar.
        print(letra, end="", flush=True)
        time.sleep(0.05)
    print()


def carregar():
    for passo in range(LARGURA + 1):
        barra = "#" * passo + "." * (LARGURA - passo)
        # \r volta o cursor para o começo da linha, e reescreve por cima.
        print(f"\r[{barra}]", end="", flush=True)
        time.sleep(0.1)
    print(" pronto!")


digitar("Olá! Preparando o programa...")
carregar()


# --- Experimento ---------------------------------------------------
# 1. Tire o flush=True. O que muda?
#
# 2. Mostre a porcentagem ao lado da barra.
