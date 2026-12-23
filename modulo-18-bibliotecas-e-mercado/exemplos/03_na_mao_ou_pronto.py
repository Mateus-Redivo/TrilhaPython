"""
Módulo 18 — Bibliotecas e o mundo real
Exemplo 03: na mão ou pronto

Este arquivo mostra:
  - o Bubble Sort e o sorted() com o mesmo resultado
  - a diferença de tempo

Como executar:
  python 03_na_mao_ou_pronto.py
"""

import random
import time

TAMANHO = 3000


def bubble_sort(numeros):
    lista = list(numeros)
    for i in range(len(lista)):
        for j in range(len(lista) - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


numeros = []
for i in range(TAMANHO):
    numeros.append(random.randint(1, 10000))

inicio = time.perf_counter()
na_mao = bubble_sort(numeros)
tempo_na_mao = time.perf_counter() - inicio

inicio = time.perf_counter()
pronto = sorted(numeros)
tempo_pronto = time.perf_counter() - inicio

print(f"Mesmo resultado? {na_mao == pronto}")
print(f"Bubble Sort: {tempo_na_mao:.4f} s")
print(f"sorted():    {tempo_pronto:.4f} s")


# --- Experimento ---------------------------------------------------
# 1. Dobre o TAMANHO. O tempo do Bubble Sort dobra ou mais que dobra?
