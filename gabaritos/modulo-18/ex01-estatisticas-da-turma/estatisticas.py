"""
Gabarito — Módulo 18, Exercício 01: Estatísticas da turma

Enunciado:
  modulo-18-bibliotecas-e-mercado/exercicios/EXERCICIO-01-estatisticas-da-turma.md

Como executar:
  python estatisticas.py
"""

import statistics


def ler_notas():
    notas = []
    while True:
        texto = input("Nota: ").strip()
        if not texto:
            return notas
        try:
            nota = float(texto)
        except ValueError:
            print("Digite um número.")
            continue
        if 0 <= nota <= 10:
            notas.append(nota)
        else:
            print("A nota deve estar entre 0 e 10.")


def main():
    notas = ler_notas()
    if not notas:
        print("Nenhuma nota digitada.")
        return
    print(f"Notas: {len(notas)} | Média: {statistics.mean(notas):.2f} "
          f"| Mediana: {statistics.median(notas):.2f} | Moda: {statistics.mode(notas):.2f}")


if __name__ == "__main__":
    main()
