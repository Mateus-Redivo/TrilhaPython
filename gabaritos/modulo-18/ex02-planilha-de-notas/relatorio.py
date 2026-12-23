"""
Gabarito — Módulo 18, Exercício 02: Planilha de notas

Enunciado:
  modulo-18-bibliotecas-e-mercado/exercicios/EXERCICIO-02-planilha-de-notas.md

Como executar:
  python relatorio.py
"""

import csv
from datetime import date
from pathlib import Path

MEDIA_MINIMA = 6.0
CAMINHO = Path(__file__).parent / f"relatorio-{date.today()}.csv"


def montar_linhas(turma):
    linhas = [["nome", "media", "situacao"]]
    for nome, primeira, segunda in turma:
        media = (primeira + segunda) / 2
        situacao = "Aprovado" if media >= MEDIA_MINIMA else "Reprovado"
        linhas.append([nome, f"{media:.2f}", situacao])
    return linhas


def main():
    turma = [["Ana", 8, 7], ["Bruno", 5, 4], ["Carla", 9, 10]]
    with open(CAMINHO, "w", encoding="utf-8", newline="") as arquivo:
        csv.writer(arquivo, delimiter=";").writerows(montar_linhas(turma))

    with open(CAMINHO, "r", encoding="utf-8", newline="") as arquivo:
        for linha in csv.reader(arquivo, delimiter=";"):
            print(linha)


if __name__ == "__main__":
    main()
