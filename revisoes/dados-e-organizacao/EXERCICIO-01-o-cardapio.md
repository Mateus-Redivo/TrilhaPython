# Revisão 1 — O cardápio (fixação)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 1 de 3 | 1h | listas paralelas, funções, métodos de texto, menu |

## Objetivo

Manter um cardápio em duas listas sem deixar uma desalinhar da outra.

## Requisitos

O cardápio são duas listas, `nomes` e `precos`, na mesma ordem.

- `normalizar(texto)`: tira espaços das pontas e deixa em minúsculas.
- `buscar(nomes, nome)`: devolve a posição ou `-1`.
- `adicionar(nomes, precos, nome, preco)`: recusa nome repetido ou vazio e devolve `True` ou `False`.
- `remover(nomes, precos, nome)`: tira das duas listas e devolve `True` ou `False`.
- `listar(nomes, precos)`.

No programa: menu `1` adicionar, `2` remover, `3` listar, `0` sair.

## Estrutura de pastas

```text
minhas-solucoes/revisoes/dados-e-organizacao/ex01/
  cardapio.py
```

## Exemplo de saída

Com a entrada abaixo, uma linha por resposta: `3`, `1`, `Suco`, `4`, `1`, ` suco `, `5`, `1`, `Coxinha`, `6`, `2`, `SUCO`, `3`, `0`. O que é digitado não aparece na transcrição.

```text
1) Adicionar  2) Remover  3) Listar  0) Sair
Opção: Cardápio vazio.
Opção: Nome: Preço: Adicionado.
Opção: Nome: Preço: Recusado.
Opção: Nome: Preço: Adicionado.
Opção: Nome: Removido.
Opção: coxinha: R$ 6.00
Opção: 
```

## Critérios de aceitação

- [ ] `Suco` e ` suco ` são o mesmo item
- [ ] Depois de remover, cada nome continua com o seu preço
- [ ] Listar o cardápio vazio mostra uma mensagem

## Dica

`pop(posicao)` nas duas listas, com a mesma posição, mantém o par.

---

Gabarito: [ex01-o-cardapio](../../gabaritos/revisoes/dados-e-organizacao/ex01-o-cardapio/), depois de tentar, não antes.

Pré-requisito: [Módulo 10 — Matrizes](../../modulo-10-matrizes/).
