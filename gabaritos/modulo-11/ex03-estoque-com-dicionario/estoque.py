"""
Gabarito — Módulo 11, Exercício 03: Estoque com dicionário

Enunciado:
  modulo-11-tuplas-e-dicionarios/exercicios/EXERCICIO-03-estoque-com-dicionario.md

Como executar:
  python estoque.py
"""

def ler_nome():
    # Padronizar na entrada faz "Caneta " e "caneta" serem a mesma chave.
    return input("Produto: ").strip().lower()


def cadastrar(estoque):
    nome = ler_nome()
    quantidade = int(input("Quantidade: "))
    if quantidade <= 0:
        print("A quantidade precisa ser maior que zero.")
        return
    estoque[nome] = estoque.get(nome, 0) + quantidade


def dar_saida(estoque):
    nome = ler_nome()
    if nome not in estoque:
        print("Produto não encontrado.")
        return
    quantidade = int(input("Quantidade: "))
    if quantidade <= 0 or quantidade > estoque[nome]:
        print("Quantidade inválida.")
        return
    estoque[nome] -= quantidade


def listar(estoque):
    if not estoque:
        print("Estoque vazio.")
        return
    for nome, quantidade in estoque.items():
        print(f"{nome}: {quantidade}")


def main():
    estoque = {}
    while True:
        print("\n1) Cadastrar  2) Saída  3) Listar  0) Sair")
        match input("Opção: ").strip():
            case "1":
                cadastrar(estoque)
            case "2":
                dar_saida(estoque)
            case "3":
                listar(estoque)
            case "0":
                break
            case _:
                print("Opção inválida.")


# Letra onde se pede número ainda quebra: tratar isso é o módulo 12.
if __name__ == "__main__":
    main()
