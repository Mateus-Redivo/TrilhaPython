# Revisão 1 — O troco da cantina (fixação)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 1 de 3 | 40 min | tipos, `input`, conversão, `//` e `%`, `if`, f-strings |

## Objetivo

Calcular um troco e dizer quais notas e moedas entregar.

## Requisitos

1. Leia o preço de um lanche, a quantidade e o valor pago, todos em reais inteiros.
2. Se o valor pago não cobre o total, mostre quanto falta e encerre.
3. Caso contrário, mostre o total, o troco e quantas notas de 10, de 5 e moedas de 1 entregar, usando o menor número possível.
4. Não mostre as linhas de quantidade zero.

## Estrutura de pastas

```text
minhas-solucoes/revisoes/fundamentos/ex01/
  troco.py
```

## Exemplo de saída

Com a entrada abaixo, uma linha por resposta: `7`, `3`, `50`. O que é digitado não aparece na transcrição.

```text
Preço do lanche: Quantidade: Valor pago: Total: R$ 21
Troco: R$ 29
Notas de 10: 2
Notas de 5: 1
Moedas de 1: 4
```

## Critérios de aceitação

- [ ] Usa `//` e `%`, sem laço
- [ ] Pagamento exato mostra troco zero e nenhuma nota
- [ ] Pagamento insuficiente mostra a diferença

## Dica

Depois das notas de 10, o que sobra é `troco % 10`.

---

Gabarito: [ex01-o-troco](../../gabaritos/revisoes/fundamentos/ex01-o-troco/), depois de tentar, não antes.

Pré-requisito: [Módulo 05 — Laços de repetição](../../modulo-05-lacos-de-repeticao/).
