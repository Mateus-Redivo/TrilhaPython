# Exercício 03 — Estoque com dicionário

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| Dicionários, nível 1 | 45 min | dicionário, `in`, `.items()`, menu |

## Objetivo

Controlar um estoque em que cada produto é achado pelo nome.

## Requisitos

1. Crie um arquivo `estoque.py`.
2. O estoque é um dicionário `nome -> quantidade`.
3. Menu em laço: `1` cadastrar, `2` dar saída, `3` listar, `0` sair.
4. Cadastrar um produto que já existe **soma** a quantidade.
5. Saída de produto inexistente, ou maior que o estoque, é recusada.
6. Os nomes ignoram maiúsculas e espaços nas pontas.

## Exemplo de saída

```text
1) Cadastrar  2) Saída  3) Listar  0) Sair
Opção: 2
Produto: borracha
Produto não encontrado.
```

## Critérios de aceitação

- [ ] `"Caneta "` e `"caneta"` são o mesmo produto
- [ ] O estoque nunca fica negativo
- [ ] Listar estoque vazio mostra uma mensagem

---

Gabarito: [gabaritos/modulo-11/ex03-estoque-com-dicionario/](../../gabaritos/modulo-11/ex03-estoque-com-dicionario/), depois de tentar, não antes.
