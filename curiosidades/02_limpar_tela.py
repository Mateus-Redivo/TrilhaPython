"""
Curiosidades — limpar o terminal

Como executar:
  python 02_limpar_tela.py
"""

import os


def limpar_tela():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


print("Esta mensagem vai sumir.")
input("Aperte Enter para limpar...")
limpar_tela()
print("Tela limpa.")


# --- Experimento ---------------------------------------------------
# 1. Chame limpar_tela() no começo do laço de um menu seu. O que
#    mais você precisa fazer para dar tempo de ler o resultado?
