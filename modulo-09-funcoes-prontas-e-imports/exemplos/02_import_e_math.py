"""
Módulo 09 — Funções prontas e imports
Exemplo 02: as formas de importar

Este arquivo mostra:
  - import, from ... import e as
  - o que o módulo math oferece

Como executar:
  python 02_import_e_math.py
"""

# Os import ficam sempre no topo do arquivo.
import math
import math as matematica
from math import ceil

ALUNOS = 17
TAMANHO_DO_GRUPO = 5

print("--- 1. import math ---")
print(f"  math.sqrt(25)  = {math.sqrt(25)}")
print(f"  math.floor(7.9) = {math.floor(7.9)}")
print(f"  math.pi        = {math.pi}")
print()


print("--- 2. from math import ceil ---")
# Importada pelo nome, a função dispensa o "math." na frente.
print(f"  Grupos necessários: {ceil(ALUNOS / TAMANHO_DO_GRUPO)}")
print()


print("--- 3. as: um apelido ---")
print(f"  matematica.sqrt(16) = {matematica.sqrt(16)}")


# --- Experimento ---------------------------------------------------
# 1. Apague a linha "import math" e rode. Qual é o primeiro erro?
#
# 2. Chame math.sqrt(-1) e leia a mensagem até o fim.
#
# 3. No terminal, digite: python -c "help('math')"
#    Ache uma função que você não conhecia.
