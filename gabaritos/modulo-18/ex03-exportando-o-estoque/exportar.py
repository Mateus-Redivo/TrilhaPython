"""
Gabarito — Módulo 18, Exercício 03: Exportando o estoque

Enunciado:
  modulo-18-bibliotecas-e-mercado/exercicios/EXERCICIO-03-exportando-o-estoque.md

Como executar:
  python exportar.py
"""

import csv
from pathlib import Path

ENTRADA = Path(__file__).parent / "estoque.txt"
SAIDA = Path(__file__).parent / "estoque.csv"


def carregar():
    produtos = []
    with open(ENTRADA, "r", encoding="utf-8") as arquivo:
        for numero, linha in enumerate(arquivo, start=1):
            try:
                nome, preco, quantidade = linha.strip().split(";")
                produtos.append([nome, float(preco), int(quantidade)])
            except ValueError:
                print(f"Linha {numero} ignorada.")
    return produtos


def exportar(produtos):
    total_geral = 0
    with open(SAIDA, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["nome", "preco", "quantidade", "total"])
        for nome, preco, quantidade in produtos:
            total = preco * quantidade
            total_geral += total
            escritor.writerow([nome, f"{preco:.2f}", quantidade, f"{total:.2f}"])
        escritor.writerow(["total geral", "", "", f"{total_geral:.2f}"])
    return total_geral


def main():
    try:
        produtos = carregar()
    except FileNotFoundError:
        print(f"Arquivo {ENTRADA.name} não encontrado.")
        return
    print(f"Total geral: R$ {exportar(produtos):.2f}")


if __name__ == "__main__":
    main()
