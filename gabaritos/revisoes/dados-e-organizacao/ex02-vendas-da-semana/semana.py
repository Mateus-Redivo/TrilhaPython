"""
Gabarito — Revisão 2 de dados e organização: As vendas da semana

Enunciado:
  revisoes/dados-e-organizacao/EXERCICIO-02-vendas-da-semana.md

Como executar:
  python semana.py
"""

PRODUTOS = ["Salgado", "Suco", "Doce"]
DIAS = ["seg", "ter", "qua", "qui", "sex"]


def totais_por_produto(vendas):
    totais = []
    for linha in vendas:
        totais.append(sum(linha))
    return totais


def totais_por_dia(vendas):
    totais = []
    for coluna in range(len(vendas[0])):
        soma = 0
        for linha in vendas:
            soma += linha[coluna]
        totais.append(soma)
    return totais


def posicao_do_maior(lista):
    maior = 0
    for posicao in range(1, len(lista)):
        if lista[posicao] > lista[maior]:
            maior = posicao
    return maior


def mostrar(rotulos, valores):
    for posicao in range(len(rotulos)):
        print(f"  {rotulos[posicao]}: {valores[posicao]}")


def main():
    vendas = [
        [30, 25, 40, 35, 50],
        [20, 22, 18, 25, 30],
        [15, 10, 12, 8, 20],
    ]
    por_produto = totais_por_produto(vendas)
    por_dia = totais_por_dia(vendas)

    print("Por produto:")
    mostrar(PRODUTOS, por_produto)
    print("Por dia:")
    mostrar(DIAS, por_dia)

    mais_fraco = 0
    for posicao in range(1, len(por_dia)):
        if por_dia[posicao] < por_dia[mais_fraco]:
            mais_fraco = posicao

    print(f"Mais vendido: {PRODUTOS[posicao_do_maior(por_produto)]}")
    print(f"Dia mais fraco: {DIAS[mais_fraco]}")


main()
