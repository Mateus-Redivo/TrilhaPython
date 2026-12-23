# Exercício 03 — Exportando o estoque (desafio)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 3 de 3 | 60 min | ler um formato e gravar outro |

## Objetivo

Levar para uma planilha os dados do estoque do
[módulo 13](../../modulo-13-arquivos/exercicios/EXERCICIO-03-estoque-persistente.md).

## Requisitos

1. Crie um arquivo `exportar.py`.
2. Leia um `estoque.txt` no formato `nome;preco;quantidade`.
3. Grave `estoque.csv` com essas colunas e mais `total` (preço vezes quantidade).
4. A última linha tem o total geral.
5. Sem o arquivo de entrada, mostre uma mensagem.
6. Linha estragada é ignorada, com um aviso dizendo o número dela.

Para testar, crie o `estoque.txt` ao lado do programa:

```text
caneta;2.5;10
caderno;18.9;2
```

## Critérios de aceitação

- [ ] O total geral do exemplo é 62.80
- [ ] Uma linha como `lixo` não derruba o programa

## Depois

Faça o mesmo com o arquivo do **seu** projeto integrador.

---

Gabarito: [gabaritos/modulo-18/ex03-exportando-o-estoque/](../../gabaritos/modulo-18/ex03-exportando-o-estoque/), depois de tentar, não antes.
