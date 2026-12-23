# Exercício 01 — Relatório com funções prontas

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 1 de 3 | 30 min | `len`, `sum`, `min`, `max`, `sorted`, `enumerate` |

## Objetivo

Gerar o relatório de uma turma **sem escrever nenhum acumulador**: tudo o que precisa já existe.

## Requisitos

1. Crie um arquivo `relatorio.py`.
2. Comece com as duas listas abaixo.
3. Mostre quantidade, maior nota, menor nota e média (duas casas).
4. Mostre a diferença entre a maior e a menor nota.
5. Liste os alunos numerados a partir de 1, com a nota, usando `enumerate`.
6. Mostre as três maiores notas, sem alterar a lista original.

```python
alunos = ["Ana", "Bruno", "Carla", "Davi", "Elisa"]
notas = [8.5, 6.0, 9.5, 4.0, 7.0]
```

## Exemplo de saída

```text
Alunos: 5
Maior: 9.5 | Menor: 4.0 | Diferença: 5.5
Média: 7.00
1. Ana - 8.5
2. Bruno - 6.0
3. Carla - 9.5
4. Davi - 4.0
5. Elisa - 7.0
Três maiores: [9.5, 8.5, 7.0]
```

## Critérios de aceitação

- [ ] Não há nenhum `for` que só some ou procure o maior
- [ ] A lista `notas` continua na ordem original no fim
- [ ] A numeração começa em 1

## Armadilha conhecida

Não chame nenhuma variável de `sum`, `max` ou `min`: a função pronta desaparece.

## Desafio opcional

Mostre o **nome** do aluno com a maior nota. Dica: `notas.index(...)`, do
[módulo 06](../../modulo-06-listas/).

---

Gabarito: [gabaritos/modulo-09/ex01-relatorio-com-funcoes-prontas/](../../gabaritos/modulo-09/ex01-relatorio-com-funcoes-prontas/), depois de tentar, não antes.
