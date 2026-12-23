"""
Módulo 11 — Tuplas e dicionários
Exemplo 03: dicionários

Este arquivo mostra:
  - criar, ler, alterar e remover
  - in e .get() para não quebrar

Como executar:
  python 03_dicionarios.py
"""

precos = {"caneta": 2.50, "caderno": 18.90}

print("--- 1. Ler pela chave ---")
print(f"  Caneta: R$ {precos['caneta']:.2f}")
print()


print("--- 2. Alterar, criar e remover ---")
precos["caneta"] = 3.00
precos["mochila"] = 129.99
del precos["caderno"]
print(f"  {precos}")
print()


print("--- 3. Quando a chave não existe ---")
print(f"  'caderno' in precos? {'caderno' in precos}")
print(f"  get sem padrão:      {precos.get('caderno')}")
print(f"  get com padrão:      {precos.get('caderno', 0)}")


# --- Experimento ---------------------------------------------------
# 1. Imprima precos["caderno"] depois do del. Qual é o erro?
#
# 2. 3.00 in precos dá True ou False? Por quê?
#
# 3. Atribua duas vezes a chave "caneta". Quantas ficam?
