"""
Gabarito — Módulo 11, Exercício 04: Contador de palavras

Enunciado:
  modulo-11-tuplas-e-dicionarios/exercicios/EXERCICIO-04-contador-de-palavras.md

Como executar:
  python contador.py
"""

PONTUACAO = ".,!?"


def limpar(texto):
    texto = texto.lower()
    for sinal in PONTUACAO:
        texto = texto.replace(sinal, "")
    return texto


def contar(texto):
    contagem = {}
    for palavra in limpar(texto).split():
        contagem[palavra] = contagem.get(palavra, 0) + 1
    return contagem


def achar_mais_frequente(contagem):
    vencedora = ""
    maior = 0
    for palavra, quantidade in contagem.items():
        if quantidade > maior:
            vencedora = palavra
            maior = quantidade
    return vencedora, maior


def main():
    contagem = contar(input("Frase: "))
    if not contagem:
        print("Nenhuma palavra digitada.")
        return
    for palavra, quantidade in contagem.items():
        print(f"{palavra}: {quantidade}")
    palavra, quantidade = achar_mais_frequente(contagem)
    print(f"Mais frequente: {palavra} ({quantidade})")


if __name__ == "__main__":
    main()
