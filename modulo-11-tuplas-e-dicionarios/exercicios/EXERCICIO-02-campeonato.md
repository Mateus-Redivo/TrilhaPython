# Exercício 02 — Campeonato

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| Tuplas, nível 2 | 45 min | lista de tuplas, desempacotamento, `return` duplo |

## Objetivo

Calcular a tabela de um campeonato a partir dos resultados.

## Requisitos

1. Crie um arquivo `campeonato.py`.
2. Cada partida é uma tupla `(time, gols_feitos, gols_sofridos)`:

```python
partidas = [("Azul", 3, 1), ("Verde", 0, 0), ("Azul", 1, 2), ("Verde", 2, 0), ("Azul", 2, 2)]
```

3. Vitória vale 3 pontos, empate vale 1.
4. Escreva `resumo(partidas, time)`, que devolve os pontos **e** o saldo de gols.
5. Os times estão numa tupla constante: `TIMES = ("Azul", "Verde")`.
6. Mostre os pontos e o saldo de cada um e diga quem é o líder.

## Exemplo de saída

```text
Azul: 4 pontos, saldo 1
Verde: 4 pontos, saldo 2
Líder: Verde
```

## Critérios de aceitação

- [ ] Empate em pontos é decidido pelo saldo
- [ ] O laço desempacota a partida em três variáveis

---

Gabarito: [gabaritos/modulo-11/ex02-campeonato/](../../gabaritos/modulo-11/ex02-campeonato/), depois de tentar, não antes.
