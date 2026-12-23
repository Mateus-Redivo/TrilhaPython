# Exercício 02 — Sorteios e medidas

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 2 de 3 | 45 min | `import`, `math`, `random`, menu em laço |

## Objetivo

Montar um programa com menu que usa dois módulos do Python.

## Requisitos

1. Crie um arquivo `sorteios.py`.
2. O menu fica em laço até a opção `0`, e tem quatro opções:
   - `1`: lançar dois dados e mostrar a soma;
   - `2`: sortear um nome de uma lista;
   - `3`: pedir o raio e mostrar a área do círculo (duas casas);
   - `4`: pedir o total de pessoas e o tamanho do grupo, e mostrar quantos grupos são necessários.
3. Cada opção é uma função.
4. Use `math.pi` e `math.ceil`. Nada de escrever `3.14`.
5. Raio negativo e tamanho de grupo zero são recusados com uma mensagem.

## Exemplo de saída

Os sorteios mudam a cada execução.

```text
1) Dados  2) Sortear nome  3) Área  4) Grupos  0) Sair
Opção: 4
Total de pessoas: 17
Pessoas por grupo: 5
São necessários 4 grupos.
```

## Critérios de aceitação

- [ ] Os `import` estão no topo do arquivo
- [ ] O arquivo **não** se chama `random.py`
- [ ] 17 pessoas em grupos de 5 dão 4 grupos
- [ ] Uma opção inexistente não derruba o programa

## Desafio opcional

Faça a opção `2` retirar o nome sorteado, para ninguém sair duas vezes.

---

Gabarito: [gabaritos/modulo-09/ex02-sorteios-e-medidas/](../../gabaritos/modulo-09/ex02-sorteios-e-medidas/), depois de tentar, não antes.
