"""
Gabarito — Módulo 11, Exercício 01: Coordenadas e trocas

Enunciado:
  modulo-11-tuplas-e-dicionarios/exercicios/EXERCICIO-01-coordenadas-e-trocas.md

Como executar:
  python coordenadas.py
"""

def somar_e_media(notas):
    soma = sum(notas)
    return soma, soma / len(notas)


soma, media = somar_e_media([7, 8, 9])
print(f"Soma: {soma} | Média: {media:.2f}")

pontos = [(1, 2), (4, 6), (0, 9)]
mais_alto = pontos[0]

# O for desempacota cada tupla direto em x e y.
for x, y in pontos:
    print(f"x={x} y={y}")
    if y > mais_alto[1]:
        mais_alto = (x, y)

print(f"Ponto mais alto: {mais_alto}")
