"""
Gabarito — Revisão 1 de fundamentos: O troco da cantina

Enunciado:
  revisoes/fundamentos/EXERCICIO-01-o-troco.md

Como executar:
  python troco.py
"""

preco = int(input("Preço do lanche: "))
quantidade = int(input("Quantidade: "))
pago = int(input("Valor pago: "))

total = preco * quantidade

if pago < total:
    print(f"Faltam R$ {total - pago}.")
else:
    troco = pago - total
    print(f"Total: R$ {total}")
    print(f"Troco: R$ {troco}")

    notas_de_10 = troco // 10
    resto = troco % 10
    notas_de_5 = resto // 5
    moedas = resto % 5

    if notas_de_10 > 0:
        print(f"Notas de 10: {notas_de_10}")
    if notas_de_5 > 0:
        print(f"Notas de 5: {notas_de_5}")
    if moedas > 0:
        print(f"Moedas de 1: {moedas}")
