"""
Gabarito — Revisão 1 de dados e organização: O cardápio

Enunciado:
  revisoes/dados-e-organizacao/EXERCICIO-01-o-cardapio.md

Como executar:
  python cardapio.py
"""

def normalizar(texto):
    return texto.strip().lower()


def buscar(nomes, nome):
    for posicao in range(len(nomes)):
        if nomes[posicao] == nome:
            return posicao
    return -1


def adicionar(nomes, precos, nome, preco):
    if nome == "" or buscar(nomes, nome) != -1:
        return False
    nomes.append(nome)
    precos.append(preco)
    return True


def remover(nomes, precos, nome):
    posicao = buscar(nomes, nome)
    if posicao == -1:
        return False
    # A mesma posição sai das duas listas, senão os preços trocam de dono
    nomes.pop(posicao)
    precos.pop(posicao)
    return True


def listar(nomes, precos):
    if len(nomes) == 0:
        print("Cardápio vazio.")
    for posicao in range(len(nomes)):
        print(f"{nomes[posicao]}: R$ {precos[posicao]:.2f}")


def main():
    nomes = []
    precos = []
    print("1) Adicionar  2) Remover  3) Listar  0) Sair")
    opcao = input("Opção: ")
    while opcao != "0":
        if opcao == "1":
            nome = normalizar(input("Nome: "))
            preco = float(input("Preço: "))
            if adicionar(nomes, precos, nome, preco):
                print("Adicionado.")
            else:
                print("Recusado.")
        elif opcao == "2":
            if remover(nomes, precos, normalizar(input("Nome: "))):
                print("Removido.")
            else:
                print("Não encontrado.")
        elif opcao == "3":
            listar(nomes, precos)
        else:
            print("Opção inválida.")
        opcao = input("Opção: ")


main()
