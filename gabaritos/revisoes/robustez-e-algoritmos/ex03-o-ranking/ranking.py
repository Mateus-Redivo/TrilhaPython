"""
Gabarito — Revisão 3 de robustez e algoritmos: O ranking de vendas

Enunciado:
  revisoes/robustez-e-algoritmos/EXERCICIO-03-o-ranking.md

Como executar:
  python ranking.py
"""

def arrecadacao(venda):
    return venda[1] * venda[2]


def ordenar_por_arrecadacao(vendas):
    """Selection Sort, da maior arrecadação para a menor, em uma cópia."""
    ordenadas = vendas[:]
    for inicio in range(len(ordenadas) - 1):
        maior = inicio
        for posicao in range(inicio + 1, len(ordenadas)):
            if arrecadacao(ordenadas[posicao]) > arrecadacao(ordenadas[maior]):
                maior = posicao
        ordenadas[inicio], ordenadas[maior] = ordenadas[maior], ordenadas[inicio]
    return ordenadas


def mostrar(vendas):
    print("Ranking por arrecadação")
    total = 0
    for posicao, venda in enumerate(vendas, start=1):
        print(f"{posicao}. {venda[0]}: R$ {arrecadacao(venda):.2f}")
        total += arrecadacao(venda)
    print(f"Total: R$ {total:.2f}")


def main():
    vendas = [["Coxinha", 34, 6.0], ["Suco", 61, 4.0], ["Doce", 20, 3.0]]
    mostrar(ordenar_por_arrecadacao(vendas))


main()
