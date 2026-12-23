"""
Módulo 11 — Tuplas e dicionários
Exemplo 02: tuplas em uso

Este arquivo mostra:
  - as operações de leitura
  - converter entre lista e tupla
  - percorrer uma lista de tuplas

Como executar:
  python 02_tuplas_em_uso.py
"""

print("--- 1. Operações ---")
numeros = (4, 9, 2, 9)
print(f"  len: {len(numeros)}   soma: {sum(numeros)}")
print(f"  fatia [1:3]: {numeros[1:3]}")
print(f"  posição do 9: {numeros.index(9)}   vezes: {numeros.count(9)}")
print(f"  ordenada (vira lista): {sorted(numeros)}")
print()


print("--- 2. Converter ---")
editavel = list(numeros)
editavel.append(1)
print(f"  lista: {editavel}")
print(f"  tupla: {tuple(editavel)}")
print()


print("--- 3. Lista de tuplas ---")
partidas = [("Azul", 3, 1), ("Verde", 0, 0)]
for time, feitos, sofridos in partidas:
    print(f"  {time}: {feitos} x {sofridos}")


# --- Experimento ---------------------------------------------------
# 1. Tente numeros.append(1) e leia o erro.
#
# 2. Acrescente uma partida com só dois itens. O que quebra?
