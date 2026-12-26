"""
Gabarito — Revisão 3 de fundamentos: O fechamento do caixa

Enunciado:
  revisoes/fundamentos/EXERCICIO-03-fechamento-do-caixa.md

Como executar:
  python caixa.py
"""

quantidade = 0
total = 0.0
maior = 0.0
acima_de_20 = 0

valor = float(input("Venda (0 encerra): "))
while valor != 0:
    if valor < 0:
        print("Valor inválido.")
    else:
        quantidade += 1
        total += valor
        if valor > maior:
            maior = valor
        if valor > 20:
            acima_de_20 += 1
    valor = float(input("Venda (0 encerra): "))

if quantidade == 0:
    print("Nenhuma venda.")
else:
    print(f"Vendas: {quantidade}")
    print(f"Total: R$ {total:.2f}")
    print(f"Média: R$ {total / quantidade:.2f}")
    print(f"Maior: R$ {maior:.2f}")
    print(f"Acima de R$ 20: {acima_de_20}")
