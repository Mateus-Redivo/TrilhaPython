"""
Gabarito — Módulo 13, Exercício 02: Agenda de contatos

Enunciado:
  modulo-13-arquivos/exercicios/EXERCICIO-02-contatos.md

Como executar:
  python agenda.py
"""

from pathlib import Path

CAMINHO = Path(__file__).parent / "agenda.txt"
SEPARADOR = ";"


def carregar():
    agenda = []    # matriz: cada linha é [nome, telefone]
    try:
        with open(CAMINHO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                agenda.append(linha.strip().split(SEPARADOR))
    except FileNotFoundError:
        pass    # primeira execução: a agenda começa vazia
    return agenda


def salvar(agenda):
    with open(CAMINHO, "w", encoding="utf-8") as arquivo:
        for nome, telefone in agenda:
            arquivo.write(f"{nome}{SEPARADOR}{telefone}\n")


def ler_nome():
    return input("Nome: ").strip().lower()


def achar_posicao(agenda, nome):
    for posicao in range(len(agenda)):
        if agenda[posicao][0] == nome:
            return posicao
    return -1


def adicionar(agenda):
    nome = ler_nome()
    telefone = input("Telefone: ").strip()
    if not nome or SEPARADOR in nome or SEPARADOR in telefone:
        print("Dados inválidos.")
        return
    posicao = achar_posicao(agenda, nome)
    if posicao == -1:
        agenda.append([nome, telefone])
    else:
        agenda[posicao][1] = telefone
    salvar(agenda)


def buscar(agenda):
    posicao = achar_posicao(agenda, ler_nome())
    if posicao == -1:
        print("Contato não encontrado.")
        return
    print(f"{agenda[posicao][0]}: {agenda[posicao][1]}")


def remover(agenda):
    posicao = achar_posicao(agenda, ler_nome())
    if posicao == -1:
        print("Contato não encontrado.")
        return
    agenda.pop(posicao)
    salvar(agenda)


def listar(agenda):
    if not agenda:
        print("Agenda vazia.")
    for nome, telefone in agenda:
        print(f"{nome}: {telefone}")


def main():
    agenda = carregar()
    while True:
        print("\n1) Adicionar  2) Buscar  3) Remover  4) Listar  0) Sair")
        match input("Opção: ").strip():
            case "1":
                adicionar(agenda)
            case "2":
                buscar(agenda)
            case "3":
                remover(agenda)
            case "4":
                listar(agenda)
            case "0":
                break
            case _:
                print("Opção inválida.")


if __name__ == "__main__":
    main()
