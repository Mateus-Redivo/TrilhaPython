# Revisão 2 — O pedido no balcão (aplicação)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 2 de 3 | 1h | `while`, `match/case`, acumulador, operadores lógicos, desconto |

## Objetivo

Montar um pedido item a item e fechar a conta com a regra de desconto.

## Requisitos

1. Mostre o menu uma vez: `1` salgado (R$ 6), `2` suco (R$ 4), `3` doce (R$ 3), `0` fechar.
2. Leia opções até o `0`, somando os preços e contando os itens. Use `match/case`.
3. Opção inexistente avisa e não conta.
4. Ao fechar, pergunte se é aluno (`s` ou `n`). Aluno com 3 itens ou mais tem 10% de desconto.
5. Mostre a quantidade de itens e o total com duas casas. Pedido vazio mostra só `Pedido vazio.`

## Estrutura de pastas

```text
minhas-solucoes/revisoes/fundamentos/ex02/
  pedido.py
```

## Exemplo de saída

Com a entrada abaixo, uma linha por resposta: `1`, `2`, `7`, `3`, `0`, `s`. O que é digitado não aparece na transcrição.

```text
1) Salgado R$ 6  2) Suco R$ 4  3) Doce R$ 3  0) Fechar
Opção: Opção: Opção: Opção inválida.
Opção: Opção: É aluno (s/n)? Itens: 3
Total: R$ 11.70
```

## Critérios de aceitação

- [ ] Uma opção inválida não altera total nem contagem
- [ ] O desconto exige as duas condições
- [ ] Pedido vazio não pergunta se é aluno

## Dica

O `case _` pega tudo o que não bateu antes.

---

Gabarito: [ex02-o-pedido](../../gabaritos/revisoes/fundamentos/ex02-o-pedido/), depois de tentar, não antes.

Pré-requisito: [Módulo 05 — Laços de repetição](../../modulo-05-lacos-de-repeticao/).
