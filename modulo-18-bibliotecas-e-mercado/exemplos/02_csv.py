"""
Módulo 18 — Bibliotecas e o mundo real
Exemplo 02: csv

Este arquivo mostra:
  - gravar uma matriz como planilha
  - ler de volta

Como executar:
  python 02_csv.py
"""

import csv
from pathlib import Path

CAMINHO = Path(__file__).parent / "notas.csv"

turma = [["Ana", 8.5], ["João", 6.0]]

with open(CAMINHO, "w", encoding="utf-8", newline="") as arquivo:
    escritor = csv.writer(arquivo, delimiter=";")
    escritor.writerow(["nome", "nota"])
    escritor.writerows(turma)

with open(CAMINHO, "r", encoding="utf-8", newline="") as arquivo:
    for linha in csv.reader(arquivo, delimiter=";"):
        print(linha)


# --- Experimento ---------------------------------------------------
# 1. Tudo o que volta é texto. Some as notas lidas: o que falta?
#
# 2. Cadastre um nome com ";" dentro. Abra o arquivo e veja as aspas.
