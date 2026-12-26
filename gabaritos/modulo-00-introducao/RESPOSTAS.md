# Gabarito — Introdução, Exercício 01: O algoritmo no papel

Enunciado: [EXERCICIO-01-o-algoritmo-no-papel.md](../../modulo-00-introducao/exercicios/EXERCICIO-01-o-algoritmo-no-papel.md)

Não existe resposta única. Esta é uma que atende aos critérios.

```mermaid
flowchart LR
    A(["Inserir o cartão"]) --> B["Digitar a senha"]
    B --> C{"Senha certa?"}
    C -->|"não"| D{"Já errou 3 vezes?"}
    D -->|"não"| B
    D -->|"sim"| X(["Bloquear o cartão"])
    C -->|"sim"| E["Digitar o valor"]
    E --> F{"Há saldo?"}
    F -->|"não"| E
    F -->|"sim"| G["Entregar o dinheiro e o cartão"]
    G --> H(["Fim"])
```

Repare em duas coisas:

- A repetição da senha **tem saída**: três erros bloqueiam o cartão.
- A repetição do valor **não tem**: quem não tem saldo nenhum fica preso. O conserto é uma opção
  "cancelar". Se o seu algoritmo previu isso, ficou melhor que este.
