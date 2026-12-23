"""
Módulo 13 — Gravar e ler arquivos
Exemplo 02: a primeira execução

Este arquivo mostra:
  - FileNotFoundError tratado
  - um contador que sobrevive ao fechar o programa

Como executar:
  python 02_arquivo_que_nao_existe.py    (rode várias vezes)
"""

from pathlib import Path

CAMINHO = Path(__file__).parent / "contador.txt"


def carregar_contador():
    try:
        with open(CAMINHO, "r", encoding="utf-8") as arquivo:
            return int(arquivo.read())
    except FileNotFoundError:
        return 0


def salvar_contador(valor):
    with open(CAMINHO, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(valor))


vezes = carregar_contador() + 1
salvar_contador(vezes)
print(f"Este programa já rodou {vezes} vez(es).")


# --- Experimento ---------------------------------------------------
# 1. Apague contador.txt e rode de novo.
#
# 2. Escreva "abc" dentro do contador.txt. Que erro aparece, e como
#    você trataria?
