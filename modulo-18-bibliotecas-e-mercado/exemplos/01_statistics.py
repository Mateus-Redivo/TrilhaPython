"""
Módulo 18 — Bibliotecas e o mundo real
Exemplo 01: statistics

Este arquivo mostra:
  - média, mediana e moda prontas
  - a lista vazia

Como executar:
  python 01_statistics.py
"""

import statistics

notas = [8.0, 6.0, 9.0, 6.0]

print(f"Média:   {statistics.mean(notas):.2f}")
print(f"Mediana: {statistics.median(notas):.2f}")
print(f"Moda:    {statistics.mode(notas):.2f}")

vazia = []
if vazia:
    print(statistics.mean(vazia))
else:
    print("Lista vazia: não existe média.")


# --- Experimento ---------------------------------------------------
# 1. Troque uma nota para 0.0. Quem muda mais, a média ou a mediana?
#
# 2. Chame statistics.mean([]) e leia o erro.
