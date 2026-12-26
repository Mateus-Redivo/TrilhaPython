"""
Gabarito — Revisão 2 de robustez e algoritmos: O estoque em arquivo

Enunciado:
  revisoes/robustez-e-algoritmos/EXERCICIO-02-estoque-em-arquivo.md

Como executar:
  python estoque.py
"""

from pathlib import Path

CAMINHO = Path(__file__).parent / "estoque.txt"


def carregar(caminho):
    estoque = []
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                try:
                    nome, quantidade = linha.strip().split(";")
                    estoque.append([nome, int(quantidade)])
                except ValueError:
                    print(f"Linha ignorada: {linha.strip()}")
    except FileNotFoundError:
        pass    # primeira execução: o estoque começa vazio
    return estoque


def salvar(caminho, estoque):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        for nome, quantidade in estoque:
            arquivo.write(f"{nome};{quantidade}\n")


def baixar(estoque, nome, quantidade):
    for produto in estoque:
        if produto[0] == nome:
            if quantidade <= 0 or quantidade > produto[1]:
                return False
            produto[1] -= quantidade
            return True
    return False


def main():
    estoque = carregar(CAMINHO)
    nome = input("Produto: ").strip().lower()
    while nome != "":
        try:
            quantidade = int(input("Quantidade: "))
        except ValueError:
            print("Quantidade inválida.")
        else:
            if baixar(estoque, nome, quantidade):
                print("Baixa feita.")
            else:
                print("Baixa recusada.")
        nome = input("Produto: ").strip().lower()

    salvar(CAMINHO, estoque)
    for produto, saldo in estoque:
        print(f"{produto}: {saldo}")


main()
