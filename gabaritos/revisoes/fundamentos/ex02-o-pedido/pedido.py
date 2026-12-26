"""
Gabarito — Revisão 2 de fundamentos: O pedido no balcão

Enunciado:
  revisoes/fundamentos/EXERCICIO-02-o-pedido.md

Como executar:
  python pedido.py
"""

print("1) Salgado R$ 6  2) Suco R$ 4  3) Doce R$ 3  0) Fechar")

total = 0
itens = 0
opcao = input("Opção: ")

while opcao != "0":
    match opcao:
        case "1":
            total += 6
            itens += 1
        case "2":
            total += 4
            itens += 1
        case "3":
            total += 3
            itens += 1
        case _:
            print("Opção inválida.")
    opcao = input("Opção: ")

if itens == 0:
    print("Pedido vazio.")
else:
    aluno = input("É aluno (s/n)? ")
    if aluno == "s" and itens >= 3:
        total = total * 0.9
    print(f"Itens: {itens}")
    print(f"Total: R$ {total:.2f}")
