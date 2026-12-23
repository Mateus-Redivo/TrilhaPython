"""
Gabarito — Módulo 09, Exercício 01: Relatório com funções prontas

Enunciado:
  modulo-09-funcoes-prontas-e-imports/exercicios/EXERCICIO-01-relatorio-com-funcoes-prontas.md

Como executar:
  python relatorio.py
"""

alunos = ["Ana", "Bruno", "Carla", "Davi", "Elisa"]
notas = [8.5, 6.0, 9.5, 4.0, 7.0]

maior = max(notas)
menor = min(notas)
media = sum(notas) / len(notas)

print(f"Alunos: {len(alunos)}")
print(f"Maior: {maior} | Menor: {menor} | Diferença: {maior - menor}")
print(f"Média: {media:.2f}")

# enumerate dá a posição; o índice da nota é a posição menos 1.
for posicao, nome in enumerate(alunos, start=1):
    print(f"{posicao}. {nome} - {notas[posicao - 1]}")

# sorted devolve uma lista nova: "notas" continua como estava.
print(f"Três maiores: {sorted(notas, reverse=True)[:3]}")

# Desafio: a posição da maior nota é a mesma do aluno.
print(f"Destaque: {alunos[notas.index(maior)]}")
