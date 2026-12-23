"""
Módulo 13 — Gravar e ler arquivos
Exemplo 01: escrever, acrescentar e ler

Este arquivo mostra:
  - os modos "w", "a" e "r"
  - o with, que fecha o arquivo sozinho

Como executar:
  python 01_escrever_e_ler.py
"""

from pathlib import Path

# Ao lado deste programa, não importa de onde ele seja chamado.
CAMINHO = Path(__file__).parent / "frutas.txt"

print("--- 1. Gravar (apaga o que havia) ---")
with open(CAMINHO, "w", encoding="utf-8") as arquivo:
    arquivo.write("maçã\n")
    arquivo.write("banana\n")

print("--- 2. Acrescentar no fim ---")
with open(CAMINHO, "a", encoding="utf-8") as arquivo:
    arquivo.write("pêssego\n")

print("--- 3. Ler linha por linha ---")
with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    for posicao, linha in enumerate(arquivo, start=1):
        print(f"  {posicao}. {linha.strip()}")


# --- Experimento ---------------------------------------------------
# 1. Troque o modo "a" por "w" no passo 2. O que sobra?
#
# 2. Tire o .strip() e rode. De onde vêm as linhas em branco?
#
# 3. Abra o frutas.txt no editor e acrescente uma linha à mão.
