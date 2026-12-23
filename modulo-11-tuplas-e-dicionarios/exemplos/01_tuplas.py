"""
Módulo 11 — Tuplas e dicionários
Exemplo 01: tuplas

Este arquivo mostra:
  - criar e ler uma tupla
  - desempacotar
  - uma função que devolve dois valores

Como executar:
  python 01_tuplas.py
"""

print("--- 1. Criar e ler ---")
ponto = (3, 7)
print(f"  ponto = {ponto}, x = {ponto[0]}, y = {ponto[1]}")
print()


print("--- 2. Desempacotar ---")
x, y = ponto
print(f"  x = {x}, y = {y}")
x, y = y, x
print(f"  trocados: x = {x}, y = {y}")
print()


print("--- 3. Dois valores de volta ---")


def menor_e_maior(numeros):
    return min(numeros), max(numeros)


menor, maior = menor_e_maior([4, 9, 2])
print(f"  menor = {menor}, maior = {maior}")


# --- Experimento ---------------------------------------------------
# 1. Escreva ponto[0] = 10 e leia o erro.
#
# 2. Compare type((5)) com type((5,)).
#
# 3. Troque para: a, b, c = ponto. O que o Python reclama?
