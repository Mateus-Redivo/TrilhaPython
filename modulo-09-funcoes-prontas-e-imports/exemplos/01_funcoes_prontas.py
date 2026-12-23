"""
Módulo 09 — Funções prontas e imports
Exemplo 01: o que já vem ligado no Python

Este arquivo mostra:
  - funções que não precisam de import
  - a diferença entre sorted() e .sort()
  - enumerate para ter posição e item juntos

Como executar:
  python 01_funcoes_prontas.py
"""

notas = [7.0, 9.5, 4.0, 8.0]

print("--- 1. Contas sobre uma lista ---")
print(f"  Quantidade: {len(notas)}")
print(f"  Soma:       {sum(notas)}")
print(f"  Menor:      {min(notas)}")
print(f"  Maior:      {max(notas)}")
print(f"  Média:      {sum(notas) / len(notas)}")
print()


print("--- 2. abs e round ---")
print(f"  abs(-5)         = {abs(-5)}")
print(f"  round(7.456, 1) = {round(7.456, 1)}")
# No meio exato, o round escolhe o número PAR.
print(f"  round(2.5)      = {round(2.5)}")
print(f"  round(3.5)      = {round(3.5)}")
print()


print("--- 3. sorted não mexe na original ---")
ordenadas = sorted(notas)
print(f"  ordenadas: {ordenadas}")
print(f"  original:  {notas}")
print(f"  da maior para a menor: {sorted(notas, reverse=True)}")
print()


print("--- 4. enumerate ---")
alunos = ["Ana", "Bruno", "Carla"]
for posicao, nome in enumerate(alunos, start=1):
    print(f"  {posicao}. {nome}")


# --- Experimento ---------------------------------------------------
# 1. Troque sorted(notas) por notas.sort() e imprima o que ele devolve.
#
# 2. Escreva "sum = 10" no começo do arquivo e rode. Leia o erro:
#    a sua variável escondeu a função pronta.
#
# 3. Tire o start=1 do enumerate. Onde a contagem começa?
