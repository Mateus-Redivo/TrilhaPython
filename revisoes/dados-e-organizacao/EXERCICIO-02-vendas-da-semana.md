# Revisão 2 — As vendas da semana (aplicação)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 2 de 3 | 1h15 | matriz, laços aninhados, funções que devolvem listas, `sum` |

## Objetivo

Ler uma tabela por linhas e por colunas.

## Requisitos

Use a matriz abaixo: uma linha por produto, uma coluna por dia, de segunda a sexta.

| Produto | seg | ter | qua | qui | sex |
| --- | --- | --- | --- | --- | --- |
| Salgado | 30 | 25 | 40 | 35 | 50 |
| Suco | 20 | 22 | 18 | 25 | 30 |
| Doce | 15 | 10 | 12 | 8 | 20 |

Escreva `totais_por_produto(vendas)` e `totais_por_dia(vendas)`, cada uma devolvendo uma lista, e `posicao_do_maior(lista)`. Mostre os dois totais, o produto que mais vendeu e o dia mais fraco.

## Estrutura de pastas

```text
minhas-solucoes/revisoes/dados-e-organizacao/ex02/
  semana.py
```

## Exemplo de saída

```text
Por produto:
  Salgado: 180
  Suco: 115
  Doce: 65
Por dia:
  seg: 65
  ter: 57
  qua: 70
  qui: 68
  sex: 100
Mais vendido: Salgado
Dia mais fraco: ter
```

## Critérios de aceitação

- [ ] Nenhuma função depende de a matriz ter 3 linhas ou 5 colunas
- [ ] A soma dos totais por produto é igual à soma dos totais por dia
- [ ] Os nomes aparecem junto dos números

## Dica

O número de colunas é `len(vendas[0])`.

---

Gabarito: [ex02-vendas-da-semana](../../gabaritos/revisoes/dados-e-organizacao/ex02-vendas-da-semana/), depois de tentar, não antes.

Pré-requisito: [Módulo 10 — Matrizes](../../modulo-10-matrizes/).
