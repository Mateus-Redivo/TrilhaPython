"""
Curiosidades — segredos da linguagem

Como executar:
  python 04_segredos_da_linguagem.py
"""

populacao = 203_080_756        # o _ só ajuda a ler
print(populacao)
print(f"{populacao:,}".replace(",", "."))

print("=" * 30)                # repetir texto
print("centralizado".center(30, "-"))

idade = 16
print(0 < idade < 18)          # comparação encadeada

# Os import ficam no topo (módulo 09). Este está aqui de propósito:
# ao ser importado, "this" imprime um poema, e queremos que saia no fim.
import this


# --- Experimento ---------------------------------------------------
# 1. Traduza uma das frases do poema que apareceu.
