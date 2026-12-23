"""
Módulo 11 — Tuplas e dicionários
Exemplo 04: percorrer e contar

Este arquivo mostra:
  - for com .items()
  - contagem de ocorrências

Como executar:
  python 04_percorrendo_e_contando.py
"""

print("--- 1. Preços ---")
precos = {"caneta": 2.50, "caderno": 18.90, "mochila": 129.99}
for produto, preco in precos.items():
    print(f"  {produto}: R$ {preco:.2f}")
print(f"  Soma: R$ {sum(precos.values()):.2f}")
print()


print("--- 2. Contagem de votos ---")
votos = ["ana", "bia", "ana", "ana", "bia"]
contagem = {}
for nome in votos:
    contagem[nome] = contagem.get(nome, 0) + 1
print(f"  {contagem}")


# --- Experimento ---------------------------------------------------
# 1. Troque contagem.get(nome, 0) por contagem[nome]. O que quebra?
#
# 2. Descubra quem teve mais votos.
