# Exercício 03 — Estoque que não esquece (desafio)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 3 de 3 | 75 min | menu, matriz, cálculo, arquivo, `try/except` |

## Objetivo

Juntar a trilha num sistema pequeno e completo: cadastra, calcula e não esquece.

## Requisitos

1. Crie um arquivo `estoque.py`. Cada produto é um registro `[nome, preco, quantidade]`.
2. Menu em laço: `1` cadastrar, `2` dar saída, `3` listar, `0` sair.
3. Listar mostra o valor de cada item (preço vezes quantidade) e o **total do estoque**.
4. Carregue de `estoque.txt` ao abrir e salve ao sair, um produto por linha, separado por `;`.
5. Arquivo inexistente: começa vazio.
6. Letra onde se pede número não derruba o programa.

## Exemplo de saída

```text
1. caneta - 10 x R$ 2.50 = R$ 25.00
2. caderno - 2 x R$ 18.90 = R$ 37.80
Total do estoque: R$ 62.80
```

## Critérios de aceitação

- [ ] Os dados sobrevivem ao fechar
- [ ] Carregar, salvar e calcular o total são funções separadas
- [ ] Nome com `;` é recusado

## Desafio opcional

Troque o texto por `json` e trate o arquivo estragado: avise, guarde uma cópia com outro nome e
comece vazio.

---

Gabarito: [gabaritos/modulo-13/ex03-estoque-persistente/](../../gabaritos/modulo-13/ex03-estoque-persistente/), depois de tentar, não antes.
