"""
Gabarito — Módulo 13, Exercício 03: Estoque que não esquece

Enunciado:
  modulo-13-arquivos/exercicios/EXERCICIO-03-estoque-persistente.md

Como executar:
  python estoque.py
"""

from pathlib import Path

CAMINHO = Path(__file__).parent / "estoque.txt"
SEPARADOR = ";"


def carregar():
    estoque = []
    try:
        with open(CAMINHO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                nome, preco, quantidade = linha.strip().split(SEPARADOR)
                estoque.append([nome, float(preco), int(quantidade)])
    except FileNotFoundError:
        pass    # primeira execução: o estoque começa vazio
    return estoque


def salvar(estoque):
    with open(CAMINHO, "w", encoding="utf-8") as arquivo:
        for nome, preco, quantidade in estoque:
            arquivo.write(f"{nome}{SEPARADOR}{preco}{SEPARADOR}{quantidade}\n")


def ler_preco():
    while True:
        try:
            preco = float(input("Preço: "))
        except ValueError:
            print("Digite um número.")
            continue
        if preco > 0:
            return preco
        print("O preço precisa ser maior que zero.")


def ler_quantidade():
    while True:
        try:
            quantidade = int(input("Quantidade: "))
        except ValueError:
            print("Digite um número inteiro.")
            continue
        if quantidade > 0:
            return quantidade
        print("A quantidade precisa ser maior que zero.")


def ler_nome():
    return input("Produto: ").strip().lower()


# Cada produto é um registro: [nome, preco, quantidade].
def achar_posicao(estoque, nome):
    for posicao in range(len(estoque)):
        if estoque[posicao][0] == nome:
            return posicao
    return -1


def cadastrar(estoque):
    nome = ler_nome()
    if not nome or SEPARADOR in nome:
        print("Nome inválido.")
        return
    preco = ler_preco()
    quantidade = ler_quantidade()
    posicao = achar_posicao(estoque, nome)
    if posicao == -1:
        estoque.append([nome, preco, quantidade])
    else:
        estoque[posicao][1] = preco
        estoque[posicao][2] += quantidade


def dar_saida(estoque):
    posicao = achar_posicao(estoque, ler_nome())
    if posicao == -1:
        print("Produto não encontrado.")
        return
    quantidade = ler_quantidade()
    if quantidade > estoque[posicao][2]:
        print("Quantidade inválida.")
        return
    estoque[posicao][2] -= quantidade


def calcular_total(estoque):
    total = 0
    for nome, preco, quantidade in estoque:
        total += preco * quantidade
    return total


def listar(estoque):
    if not estoque:
        print("Estoque vazio.")
        return
    for posicao, produto in enumerate(estoque, start=1):
        nome, preco, quantidade = produto
        print(f"{posicao}. {nome} - {quantidade} x R$ {preco:.2f} = R$ {preco * quantidade:.2f}")
    print(f"Total do estoque: R$ {calcular_total(estoque):.2f}")


def main():
    estoque = carregar()
    while True:
        print("\n1) Cadastrar  2) Saída  3) Listar  0) Sair")
        match input("Opção: ").strip():
            case "1":
                cadastrar(estoque)
            case "2":
                dar_saida(estoque)
            case "3":
                listar(estoque)
            case "0":
                salvar(estoque)
                break
            case _:
                print("Opção inválida.")


if __name__ == "__main__":
    main()
