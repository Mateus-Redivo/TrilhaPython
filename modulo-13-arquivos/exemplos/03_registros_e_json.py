"""
Módulo 13 — Gravar e ler arquivos
Exemplo 03: registros em texto e em JSON

Este arquivo mostra:
  - uma linha por registro, com split
  - o mesmo com o módulo json

Como executar:
  python 03_registros_e_json.py
"""

import json
from pathlib import Path

PASTA = Path(__file__).parent
CAMINHO_TEXTO = PASTA / "alunos.txt"
CAMINHO_JSON = PASTA / "alunos.json"

# Cada registro é uma linha da matriz: [nome, nota].
alunos = [["Ana", 8.5], ["João", 6.0]]

print("--- 1. Uma linha por registro ---")
with open(CAMINHO_TEXTO, "w", encoding="utf-8") as arquivo:
    for aluno in alunos:
        arquivo.write(f"{aluno[0]};{aluno[1]}\n")

carregados = []
with open(CAMINHO_TEXTO, "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        nome, nota = linha.strip().split(";")
        carregados.append([nome, float(nota)])
print(f"  {carregados}")
print()


print("--- 2. JSON ---")
with open(CAMINHO_JSON, "w", encoding="utf-8") as arquivo:
    json.dump(alunos, arquivo, ensure_ascii=False, indent=2)

with open(CAMINHO_JSON, "r", encoding="utf-8") as arquivo:
    print(f"  {json.load(arquivo)}")


# --- Experimento ---------------------------------------------------
# 1. Cadastre um nome com ";" dentro. O que acontece em cada formato?
#
# 2. Abra alunos.json no editor. Tire o ensure_ascii=False e compare.
