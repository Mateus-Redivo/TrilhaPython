"""
Gabarito — Revisão 1 de robustez e algoritmos: A entrada que não derruba

Enunciado:
  revisoes/robustez-e-algoritmos/EXERCICIO-01-entrada-que-nao-derruba.md

Como executar:
  python conta.py
"""

def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            numero = int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro.")
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f"Digite um número de {minimo} a {maximo}.")


def ler_preco(mensagem):
    while True:
        try:
            preco = float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Digite um valor, como 12,50.")
            continue
        if preco > 0:
            return preco
        print("O valor precisa ser maior que zero.")


def dividir(total, pessoas):
    try:
        return total / pessoas
    except ZeroDivisionError:
        return None


def main():
    total = ler_preco("Total da conta: ")
    pessoas = ler_inteiro("Pessoas: ", 0, 30)
    try:
        parte = dividir(total, pessoas)
        if parte is None:
            print("Ninguém para dividir.")
        else:
            print(f"Cada um paga R$ {parte:.2f}")
    finally:
        print("Conta encerrada.")


main()
