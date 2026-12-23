# Exercício 05 — Gastos por categoria (desafio)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| Tuplas e dicionários | 60 min | menu, lista de tuplas, soma por categoria |

## Objetivo

Um sisteminha de controle de gastos.

## Requisitos

1. Crie um arquivo `gastos.py`.
2. Cada gasto é uma tupla `(descricao, categoria, valor)`, guardada numa lista.
3. Menu em laço: `1` registrar, `2` listar, `3` total por categoria, `4` maior categoria, `0` sair.
4. A categoria ignora maiúsculas e espaços.
5. O total por categoria é calculado com um dicionário.
6. Valor zero ou negativo é recusado.

## Exemplo de saída

```text
alimentação: R$ 45.50
transporte: R$ 12.00
Maior categoria: alimentação (R$ 45.50)
```

## Critérios de aceitação

- [ ] As categorias aparecem em ordem alfabética
- [ ] Sem gastos registrados, as opções 2, 3 e 4 mostram uma mensagem
- [ ] O cálculo dos totais está numa função que devolve o dicionário

---

Gabarito: [gabaritos/modulo-11/ex05-gastos-por-categoria/](../../gabaritos/modulo-11/ex05-gastos-por-categoria/), depois de tentar, não antes.
