# Revisão 3 — O fechamento do caixa (desafio)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 3 de 3 | 1h15 | laço com sentinela, validação, contador, acumulador, maior valor |

## Objetivo

Resumir as vendas de um dia sem guardar uma lista delas.

## Requisitos

1. Leia o valor de cada venda até digitarem `0`.
2. Valor negativo é recusado com aviso e não entra em nada.
3. No fim, mostre: quantas vendas, total, média, maior venda e quantas passaram de R$ 20.
4. Sem nenhuma venda, mostre `Nenhuma venda.`

## Estrutura de pastas

```text
minhas-solucoes/revisoes/fundamentos/ex03/
  caixa.py
```

## Exemplo de saída

Com a entrada abaixo, uma linha por resposta: `12.5`, `-3`, `30`, `7.5`, `0`. O que é digitado não aparece na transcrição.

```text
Venda (0 encerra): Venda (0 encerra): Valor inválido.
Venda (0 encerra): Venda (0 encerra): Venda (0 encerra): Vendas: 3
Total: R$ 50.00
Média: R$ 16.67
Maior: R$ 30.00
Acima de R$ 20: 1
```

## Critérios de aceitação

- [ ] Sem listas: só variáveis simples
- [ ] Não há divisão por zero quando não há vendas
- [ ] O `0` e os negativos não entram na média

## Dica

Para o maior valor, comece com zero: toda venda válida é maior que isso.

---

Gabarito: [ex03-fechamento-do-caixa](../../gabaritos/revisoes/fundamentos/ex03-fechamento-do-caixa/), depois de tentar, não antes.

Pré-requisito: [Módulo 05 — Laços de repetição](../../modulo-05-lacos-de-repeticao/).
