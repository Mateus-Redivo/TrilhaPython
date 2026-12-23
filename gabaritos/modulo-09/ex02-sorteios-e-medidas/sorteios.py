"""
Gabarito — Módulo 09, Exercício 02: Sorteios e medidas

Enunciado:
  modulo-09-funcoes-prontas-e-imports/exercicios/EXERCICIO-02-sorteios-e-medidas.md

Como executar:
  python sorteios.py
"""

import math
import random

NOMES = ["Ana", "Bruno", "Carla", "Davi", "Elisa"]


def lancar_dados():
    primeiro = random.randint(1, 6)
    segundo = random.randint(1, 6)
    print(f"{primeiro} + {segundo} = {primeiro + segundo}")


def sortear_nome():
    print(f"Sorteado: {random.choice(NOMES)}")


def mostrar_area():
    raio = float(input("Raio: "))
    if raio < 0:
        print("O raio não pode ser negativo.")
        return
    print(f"Área: {math.pi * raio ** 2:.2f}")


def mostrar_grupos():
    total = int(input("Total de pessoas: "))
    tamanho = int(input("Pessoas por grupo: "))
    if tamanho <= 0:
        print("O grupo precisa ter pelo menos 1 pessoa.")
        return
    # ceil arredonda para cima: quem sobra também precisa de um grupo.
    print(f"São necessários {math.ceil(total / tamanho)} grupos.")


def main():
    while True:
        print("\n1) Dados  2) Sortear nome  3) Área  4) Grupos  0) Sair")
        match input("Opção: ").strip():
            case "1":
                lancar_dados()
            case "2":
                sortear_nome()
            case "3":
                mostrar_area()
            case "4":
                mostrar_grupos()
            case "0":
                break
            case _:
                print("Opção inválida.")


# Letra no lugar de número ainda quebra: tratar isso é o módulo 12.
if __name__ == "__main__":
    main()
