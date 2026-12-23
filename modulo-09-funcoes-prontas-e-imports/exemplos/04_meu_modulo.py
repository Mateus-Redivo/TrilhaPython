"""
Módulo 09 — Funções prontas e imports
Exemplo 04: usando um módulo que nós escrevemos

Este arquivo mostra:
  - importar um arquivo .py da mesma pasta
  - usar as funções e as constantes dele

Como executar:
  python 04_meu_modulo.py
"""

import ferramentas

notas = [5.5, 7.0, 8.0]
media = ferramentas.calcular_media(notas)

print(f"Média: {media:.2f}")
print(f"Nota mínima: {ferramentas.NOTA_MINIMA}")

if ferramentas.foi_aprovado(media):
    print("Aprovado")
else:
    print("Reprovado")


# --- Experimento ---------------------------------------------------
# 1. Rode "python ferramentas.py" e depois este arquivo. Por que o
#    "Teste rápido" só aparece no primeiro?
#
# 2. Em ferramentas.py, tire o if __name__ e deixe os print soltos.
#    Rode este arquivo de novo.
#
# 3. Troque para: from ferramentas import calcular_media. O que mais
#    precisa mudar aqui?
