"""
Gabarito — Revisão 3 de dados e organização: Os códigos de pedido

Enunciado:
  revisoes/dados-e-organizacao/EXERCICIO-03-codigos-de-pedido.md

Como executar:
  python main.py
"""

from pedidos import codigo, interpretar, valido


def main():
    numero = 1
    texto = input("Pedido: ")
    while texto != "":
        if valido(texto):
            pedido = interpretar(texto)
            nome = pedido[1]
            print(f"{codigo(pedido[0], nome, numero)} | {nome} | {', '.join(pedido[2])}")
            numero += 1
        else:
            print("Pedido inválido.")
        texto = input("Pedido: ")


main()
