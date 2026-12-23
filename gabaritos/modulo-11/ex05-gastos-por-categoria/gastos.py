"""
Gabarito — Módulo 11, Exercício 05: Gastos por categoria

Enunciado:
  modulo-11-tuplas-e-dicionarios/exercicios/EXERCICIO-05-gastos-por-categoria.md

Como executar:
  python gastos.py
"""


def registrar(gastos):
    descricao = input("Descrição: ").strip()
    categoria = input("Categoria: ").strip().lower()
    valor = float(input("Valor: "))
    if not descricao or not categoria or valor <= 0:
        print("Dados inválidos.")
        return
    gastos.append((descricao, categoria, valor))


def calcular_totais(gastos):
    totais = {}
    for descricao, categoria, valor in gastos:
        totais[categoria] = totais.get(categoria, 0) + valor
    return totais


def listar(gastos):
    for descricao, categoria, valor in gastos:
        print(f"{descricao} ({categoria}): R$ {valor:.2f}")


def mostrar_totais(gastos):
    totais = calcular_totais(gastos)
    for categoria in sorted(totais):
        print(f"{categoria}: R$ {totais[categoria]:.2f}")


def mostrar_maior(gastos):
    maior_categoria = ""
    maior_total = 0
    for categoria, total in calcular_totais(gastos).items():
        if total > maior_total:
            maior_categoria = categoria
            maior_total = total
    print(f"Maior categoria: {maior_categoria} (R$ {maior_total:.2f})")


def main():
    gastos = []
    while True:
        print("\n1) Registrar  2) Listar  3) Por categoria  4) Maior  0) Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao in ("2", "3", "4") and not gastos:
            print("Nenhum gasto registrado.")
            continue
        match opcao:
            case "1":
                registrar(gastos)
            case "2":
                listar(gastos)
            case "3":
                mostrar_totais(gastos)
            case "4":
                mostrar_maior(gastos)
            case _:
                print("Opção inválida.")


# Letra no valor ainda quebra: tratar isso é o módulo 12.
if __name__ == "__main__":
    main()
