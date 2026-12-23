"""
Gabarito — Módulo 13, Exercício 01: Diário

Enunciado:
  modulo-13-arquivos/exercicios/EXERCICIO-01-diario.md

Como executar:
  python diario.py
"""

from datetime import date
from pathlib import Path

CAMINHO = Path(__file__).parent / "diario.txt"


def anotar():
    texto = input("Anotação: ").strip()
    if not texto:
        print("Nada para anotar.")
        return
    hoje = date.today()
    with open(CAMINHO, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{hoje.day:02d}/{hoje.month:02d}/{hoje.year} - {texto}\n")


def ler():
    try:
        with open(CAMINHO, "r", encoding="utf-8") as arquivo:
            for posicao, linha in enumerate(arquivo, start=1):
                print(f"{posicao}. {linha.strip()}")
    except FileNotFoundError:
        print("Nenhuma anotação ainda.")


def main():
    while True:
        print("\n1) Anotar  2) Ler  0) Sair")
        match input("Opção: ").strip():
            case "1":
                anotar()
            case "2":
                ler()
            case "0":
                break
            case _:
                print("Opção inválida.")


if __name__ == "__main__":
    main()
