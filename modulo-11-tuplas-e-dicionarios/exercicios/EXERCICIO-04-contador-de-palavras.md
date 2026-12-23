# Exercício 04 — Contador de palavras

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| Dicionários, nível 2 | 45 min | contagem, `split`, `.items()`, funções |

## Objetivo

Descobrir quais palavras mais aparecem num texto.

## Requisitos

1. Crie um arquivo `contador.py`.
2. Peça uma frase ao usuário.
3. Ignore maiúsculas e os sinais `.` `,` `!` `?`.
4. Escreva `contar(texto)`, que devolve o dicionário `palavra -> quantidade`.
5. Mostre cada palavra com a contagem e depois a mais frequente.

## Exemplo de saída

```text
Frase: O rato roeu a roupa. O rei riu, o rato não!
o: 3
rato: 2
roeu: 1
a: 1
roupa: 1
rei: 1
riu: 1
não: 1
Mais frequente: o (3)
```

## Critérios de aceitação

- [ ] `"O"` e `"o"` contam como a mesma palavra
- [ ] A pontuação não entra na palavra
- [ ] Frase vazia mostra uma mensagem, sem quebrar

---

Gabarito: [gabaritos/modulo-11/ex04-contador-de-palavras/](../../gabaritos/modulo-11/ex04-contador-de-palavras/), depois de tentar, não antes.
