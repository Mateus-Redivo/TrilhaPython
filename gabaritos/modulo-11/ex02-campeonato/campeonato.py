"""
Gabarito — Módulo 11, Exercício 02: Campeonato

Enunciado:
  modulo-11-tuplas-e-dicionarios/exercicios/EXERCICIO-02-campeonato.md

Como executar:
  python campeonato.py
"""

TIMES = ("Azul", "Verde")
PONTOS_VITORIA = 3
PONTOS_EMPATE = 1


def resumo(partidas, time_procurado):
    pontos = 0
    saldo = 0
    for time, feitos, sofridos in partidas:
        if time != time_procurado:
            continue
        saldo += feitos - sofridos
        if feitos > sofridos:
            pontos += PONTOS_VITORIA
        elif feitos == sofridos:
            pontos += PONTOS_EMPATE
    return pontos, saldo


def main():
    partidas = [("Azul", 3, 1), ("Verde", 0, 0), ("Azul", 1, 2),
                ("Verde", 2, 0), ("Azul", 2, 2)]
    lider = TIMES[0]
    for time in TIMES:
        pontos, saldo = resumo(partidas, time)
        print(f"{time}: {pontos} pontos, saldo {saldo}")
        # Tuplas se comparam item a item: primeiro os pontos, depois o saldo.
        if (pontos, saldo) > resumo(partidas, lider):
            lider = time
    print(f"Líder: {lider}")


if __name__ == "__main__":
    main()
