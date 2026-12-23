"""
Gabarito — Módulo 09, Exercício 03: Minha biblioteca (as regras)

Enunciado:
  modulo-09-funcoes-prontas-e-imports/exercicios/EXERCICIO-03-minha-biblioteca.md

Como executar:
  python validacoes.py
"""

NOTA_MINIMA_VALIDA = 0
NOTA_MAXIMA_VALIDA = 10


def nota_e_valida(nota):
    return NOTA_MINIMA_VALIDA <= nota <= NOTA_MAXIMA_VALIDA


def nome_e_valido(nome):
    # Texto vazio vale False; qualquer outro vale True.
    return bool(nome.strip())


def calcular_media(notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)


if __name__ == "__main__":
    print(nota_e_valida(10), nota_e_valida(10.5))       # True False
    print(nome_e_valido("Ana"), nome_e_valido("   "))   # True False
    print(calcular_media([6, 8]), calcular_media([]))   # 7.0 0
