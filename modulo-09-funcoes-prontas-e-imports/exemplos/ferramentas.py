"""
Módulo 09 — Funções prontas e imports
Um módulo nosso: funções para serem importadas por outros arquivos

Como executar:
  python ferramentas.py      (roda a demonstração do fim)
  python 04_meu_modulo.py    (importa as funções, sem a demonstração)
"""

NOTA_MINIMA = 6.0


def calcular_media(notas):
    return sum(notas) / len(notas)


def foi_aprovado(media):
    return media >= NOTA_MINIMA


# Só roda quando ESTE arquivo é o que mandaram executar.
if __name__ == "__main__":
    print("Teste rápido do módulo:")
    print(f"  calcular_media([6, 8]) = {calcular_media([6, 8])}")
    print(f"  foi_aprovado(5)        = {foi_aprovado(5)}")
