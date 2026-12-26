# Revisão 3 — Os códigos de pedido (desafio)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 3 de 3 | 1h30 | `split`, `join`, fatiamento, funções, dois arquivos com `import` |

## Objetivo

Interpretar textos digitados de um jeito livre e separar o programa em dois arquivos.

## Requisitos

Cada pedido chega como um texto no formato `turma;nome;itens`, com os itens separados por vírgula. Exemplo: `2a; ana souza ;coxinha, suco`.

Em `pedidos.py`, escreva:

- `valido(texto)`: tem exatamente três partes separadas por `;`, nenhuma vazia;
- `interpretar(texto)`: devolve a lista `[turma, nome, itens]`, com a turma em maiúsculas, o nome com iniciais maiúsculas e os itens como lista, sem espaços sobrando;
- `codigo(turma, nome, numero)`: turma, hífen, as três primeiras letras do nome em maiúsculas, hífen e o número com três dígitos.

Em `main.py`, importe as três, leia pedidos até uma linha vazia e mostre o código, o nome e os itens de cada um. Linha inválida é recusada e não gasta número.

## Estrutura de pastas

```text
minhas-solucoes/revisoes/dados-e-organizacao/ex03/
  pedidos.py
  main.py
```

## Exemplo de saída

Com a entrada abaixo, uma linha por resposta: `2a; ana souza ;coxinha, suco`, `3b;bruno`, `1c;carla dias;doce`, ``. O que é digitado não aparece na transcrição.

```text
Pedido: 2A-ANA-001 | Ana Souza | coxinha, suco
Pedido: Pedido inválido.
Pedido: 1C-CAR-002 | Carla Dias | doce
Pedido: 
```

## Critérios de aceitação

- [ ] `pedidos.py` não usa `input` nem `print`
- [ ] A numeração não pula quando uma linha é recusada
- [ ] Espaços sobrando não aparecem na saída

## Dica

Uma f-string com `{numero:03}` preenche com zeros à esquerda.

---

Gabarito: [ex03-codigos-de-pedido](../../gabaritos/revisoes/dados-e-organizacao/ex03-codigos-de-pedido/), depois de tentar, não antes.

Pré-requisito: [Módulo 10 — Matrizes](../../modulo-10-matrizes/).
