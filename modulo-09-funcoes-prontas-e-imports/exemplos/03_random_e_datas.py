"""
Módulo 09 — Funções prontas e imports
Exemplo 03: sorteios e datas

Este arquivo mostra:
  - randint, choice e shuffle
  - random.seed para repetir o mesmo sorteio
  - contas com datas

Como executar:
  python 03_random_e_datas.py

A saída muda a cada execução (é um sorteio).
"""

import random
from datetime import date

print("--- 1. Sorteios ---")
print(f"  Dado:    {random.randint(1, 6)}")
print(f"  Jogada:  {random.choice(['pedra', 'papel', 'tesoura'])}")

cartas = ["A", "K", "Q", "J"]
random.shuffle(cartas)          # muda a própria lista e devolve None
print(f"  Cartas:  {cartas}")
print()


print("--- 2. Sorteio que se repete ---")
random.seed(42)
primeiro = random.randint(1, 100)
random.seed(42)
segundo = random.randint(1, 100)
print(f"  Com a mesma semente: {primeiro} e {segundo}")
print()


print("--- 3. Datas ---")
hoje = date.today()
ultimo_dia_do_ano = date(hoje.year, 12, 31)
print(f"  Hoje: {hoje.day:02d}/{hoje.month:02d}/{hoje.year}")
print(f"  Faltam {(ultimo_dia_do_ano - hoje).days} dias para acabar o ano")


# --- Experimento ---------------------------------------------------
# 1. Rode três vezes. O que muda e o que se repete?
#
# 2. Mova o random.seed(42) para o topo do arquivo. E agora?
#
# 3. Calcule quantos dias você já viveu, com date(ano, mes, dia).
