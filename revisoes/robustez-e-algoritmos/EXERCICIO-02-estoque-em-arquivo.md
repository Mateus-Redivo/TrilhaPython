# Revisão 2 — O estoque em arquivo (aplicação)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 2 de 3 | 1h30 | leitura e escrita de arquivo, `FileNotFoundError`, `try/except`, funções |

## Objetivo

Fazer o estoque sobreviver ao fim do programa, mesmo com um arquivo imperfeito.

## Requisitos

O arquivo `estoque.txt` tem uma linha por produto, no formato `nome;quantidade`.

- `carregar(caminho)`: devolve uma matriz `[[nome, quantidade], ...]`. Arquivo que não existe dá estoque vazio; linha que não dá para entender é ignorada com aviso.
- `salvar(caminho, estoque)`.
- `baixar(estoque, nome, quantidade)`: `False` se o produto não existe, a quantidade não é positiva ou é maior que o saldo.

No programa: leia produto e quantidade para dar baixa, até um nome vazio. Salve no fim e mostre o estoque.

## Estrutura de pastas

```text
minhas-solucoes/revisoes/robustez-e-algoritmos/ex02/
  estoque.py
```

## Exemplo de saída

Começando com o arquivo `estoque.txt` assim:

```text
coxinha;5
suco;12
linha estragada
doce;0
```

Com a entrada abaixo, uma linha por resposta: `coxinha`, `2`, `doce`, `1`, `suco`, `muitos`, ``. O que é digitado não aparece na transcrição.

```text
Linha ignorada: linha estragada
Produto: Quantidade: Baixa feita.
Produto: Quantidade: Baixa recusada.
Produto: Quantidade: Quantidade inválida.
Produto: coxinha: 3
suco: 12
doce: 0
```

## Critérios de aceitação

- [ ] Rodar sem o arquivo não derruba o programa
- [ ] Uma baixa recusada não muda o estoque
- [ ] Rodar de novo parte do que foi salvo
- [ ] O arquivo é aberto com `with` e `encoding="utf-8"`

## Dica

Uma linha sem `;` falha ao desempacotar o `split` em duas variáveis: é um `ValueError`.

---

Gabarito: [ex02-estoque-em-arquivo](../../gabaritos/revisoes/robustez-e-algoritmos/ex02-estoque-em-arquivo/), depois de tentar, não antes.

Pré-requisito: [Módulo 15 — Leitura e refatoração](../../modulo-15-leitura-e-refatoracao/).
