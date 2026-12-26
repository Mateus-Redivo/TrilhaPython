# Revisão 3 — O ranking de vendas (desafio)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 3 de 3 | 1h30 | refatoração, ordenação implementada por você, funções pequenas, matriz |

## Objetivo

Trocar uma escada de `if` por dados em uma lista e um algoritmo de ordenação, sem mudar a saída.

## Requisitos

Parta do [antes.py](antes.py). Rode e guarde a saída antes de mexer.

- Troque as variáveis numeradas por uma matriz `[nome, quantidade, preco]`.
- Escreva `arrecadacao(venda)`.
- Ordene da maior para a menor com um algoritmo seu (Selection ou Insertion Sort), sem `sort` nem `sorted`.
- Mostre o ranking com um laço.

Faça uma mudança de cada vez, rodando o programa entre elas.

## Estrutura de pastas

```text
minhas-solucoes/revisoes/robustez-e-algoritmos/ex03/
  ranking.py
```

## Exemplo de saída

```text
Ranking por arrecadação
1. Suco: R$ 244.00
2. Coxinha: R$ 204.00
3. Doce: R$ 60.00
Total: R$ 508.00
```

## Critérios de aceitação

- [ ] A saída é idêntica à do programa original
- [ ] Acrescentar um quarto produto é uma linha nova
- [ ] A ordenação não usa `sort` nem `sorted`
- [ ] A matriz original não é alterada pela função de ordenar

## Dica

Ordene uma cópia: `vendas[:]`.

---

Gabarito: [ex03-o-ranking](../../gabaritos/revisoes/robustez-e-algoritmos/ex03-o-ranking/), depois de tentar, não antes.

Pré-requisito: [Módulo 15 — Leitura e refatoração](../../modulo-15-leitura-e-refatoracao/).
