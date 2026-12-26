# Revisão 1 — A entrada que não derruba (fixação)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 1 de 3 | 50 min | `try/except`, `finally`, validação em funções |

## Objetivo

Escrever funções de leitura em que se possa confiar.

## Requisitos

- `ler_inteiro(mensagem, minimo, maximo)` e `ler_preco(mensagem)` repetem até a entrada ser válida. O preço aceita vírgula ou ponto e precisa ser maior que zero.
- `dividir(total, pessoas)`: devolve a parte de cada um, ou `None` quando `pessoas` é zero, tratando `ZeroDivisionError`.
- No programa, leia o total da conta e o número de pessoas (0 a 30), mostre a parte de cada um e, num `finally`, a linha `Conta encerrada.`

## Estrutura de pastas

```text
minhas-solucoes/revisoes/robustez-e-algoritmos/ex01/
  conta.py
```

## Exemplo de saída

Com a entrada abaixo, uma linha por resposta: `dez`, `-1`, `50,40`, `x`, `99`, `4`. O que é digitado não aparece na transcrição.

```text
Total da conta: Digite um valor, como 12,50.
Total da conta: O valor precisa ser maior que zero.
Total da conta: Pessoas: Digite um número inteiro.
Pessoas: Digite um número de 0 a 30.
Pessoas: Cada um paga R$ 12.60
Conta encerrada.
```

## Critérios de aceitação

- [ ] Letras em qualquer pergunta não derrubam o programa
- [ ] Nenhum `except` sem o nome da exceção
- [ ] `12,50` e `12.50` valem o mesmo

## Dica

Troque a vírgula por ponto antes de chamar `float`.

---

Gabarito: [ex01-entrada-que-nao-derruba](../../gabaritos/revisoes/robustez-e-algoritmos/ex01-entrada-que-nao-derruba/), depois de tentar, não antes.

Pré-requisito: [Módulo 15 — Leitura e refatoração](../../modulo-15-leitura-e-refatoracao/).
