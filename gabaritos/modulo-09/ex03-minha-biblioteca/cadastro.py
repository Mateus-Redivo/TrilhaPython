"""
Gabarito — Módulo 09, Exercício 03: Minha biblioteca (a conversa)

Enunciado:
  modulo-09-funcoes-prontas-e-imports/exercicios/EXERCICIO-03-minha-biblioteca.md

Como executar:
  python cadastro.py
"""

import validacoes

QUANTIDADE_DE_NOTAS = 3


def ler_nome():
    nome = input("Nome: ")
    while not validacoes.nome_e_valido(nome):
        print("Nome inválido.")
        nome = input("Nome: ")
    return nome.strip()


def ler_nota(numero):
    nota = float(input(f"Nota {numero}: "))
    while not validacoes.nota_e_valida(nota):
        print("Nota inválida.")
        nota = float(input(f"Nota {numero}: "))
    return nota


def main():
    nome = ler_nome()
    notas = []
    for numero in range(1, QUANTIDADE_DE_NOTAS + 1):
        notas.append(ler_nota(numero))
    print(f"{nome}: média {validacoes.calcular_media(notas):.2f}")


if __name__ == "__main__":
    main()
