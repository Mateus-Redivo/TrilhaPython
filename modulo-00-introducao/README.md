# Introdução — A trilha em linguagem simples

Antes de instalar qualquer coisa, vale entender do que se está falando. Variável, laço, função,
algoritmo: a trilha usa essas palavras o tempo todo, e é mais fácil aprender cada uma quando você já
sabe, por alto, o que ela quer dizer. Esta introdução conta tudo com cenas do dia a dia, sem pedir
computador.

## Objetivos de aprendizagem

Ao final desta introdução você será capaz de:

- [ ] Explicar com suas palavras o que é um algoritmo
- [ ] Dizer a diferença entre o algoritmo e o programa
- [ ] Explicar o que o Python faz com o arquivo que você escreve
- [ ] Reconhecer decisão e repetição numa tarefa do dia a dia

## Pré-requisitos

Nenhum além da vontade de ler.

## Conceito

### Algoritmo: a receita

Um **algoritmo** é uma sequência de passos que resolve um problema. Receita de bolo, instrução para
montar um móvel, o caminho até a escola: tudo isso é algoritmo.

O computador segue a receita **ao pé da letra**. Ele não "entende o que você quis dizer". Se a
receita diz "asse o bolo" sem dizer por quanto tempo, uma pessoa se vira; o computador, não.

### Atravessando a rua

```mermaid
flowchart TD
    A(["Chegar na calçada"]) --> B["Olhar para os dois lados"]
    B --> C{"Vem carro?"}
    C -->|"sim"| D["Esperar"]
    D --> B
    C -->|"não"| E["Atravessar"]
    E --> F(["Chegar do outro lado"])
```

Sem saber, você já viu as três peças de qualquer programa:

| Na rua | No programa | Onde você aprende |
| --- | --- | --- |
| Olhar, depois atravessar: um passo após o outro | **Sequência** | Módulo 00 |
| "Vem carro?" | **Decisão** (`if`) | Módulo 04 |
| Esperar e olhar de novo, até dar | **Repetição** (`while`) | Módulo 05 |

Esse desenho chama-se **fluxograma**: a oval marca o começo e o fim, o retângulo é uma ação e o
losango é uma pergunta.

### Do algoritmo ao programa

O algoritmo é a ideia. O **programa** é a ideia escrita numa linguagem que a máquina consegue
seguir. Aqui a linguagem é o **Python**.

```mermaid
flowchart LR
    P["O problema<br>'qual é a média?'"] --> A["O algoritmo<br>somar e dividir"]
    A --> C["O código<br>media.py"]
    C --> I["O interpretador<br>python"]
    I --> S["A saída na tela"]
```

Você escreve um arquivo de texto terminado em `.py`. O **interpretador** (o programa `python`, que
você instala) lê esse arquivo de cima para baixo e faz o que cada linha manda. Se uma linha dá erro,
ele para e conta em qual foi. (Erro de escrita, como um parêntese aberto, ele percebe antes de
começar.)

### O resto da trilha em uma cozinha

| Na cozinha | No programa | Módulo |
| --- | --- | --- |
| O pote com etiqueta "açúcar" | **Variável** | 01 |
| Somar as medidas, comparar o ponto | **Operadores** | 02 |
| Perguntar "quantas pessoas vão comer?" | **Entrada e saída** | 03 |
| "Se a massa estiver mole, mais farinha" | **Condicional** | 04 |
| "Mexa até engrossar" | **Laço** | 05 |
| A lista de ingredientes | **Lista** | 06 |
| O texto da receita | **String** | 07 |
| "Faça o recheio" (uma receita dentro da outra) | **Função** | 08 |
| O livro de receitas que você não precisou escrever | **Módulo** importado | 09 |
| A agenda de telefones: você procura pelo nome | **Dicionário** | 11 (opcional) |
| O caderno onde a receita fica anotada | **Arquivo** | 13 |

## Exercícios

1. [EXERCICIO-01-o-algoritmo-no-papel.md](exercicios/EXERCICIO-01-o-algoritmo-no-papel.md)
   (nível 1): escrever um algoritmo sem computador.

## Auto-avaliação

- [ ] Sei dar um exemplo de algoritmo que não tem nada a ver com computador
- [ ] Sei apontar, num fluxograma, a decisão e a repetição
- [ ] Sei dizer quem lê o arquivo `.py`

## Erros comuns

| Erro | O que está acontecendo |
| --- | --- |
| Começar pelo código | sem os passos claros, o código vira tentativa e erro |
| Pular um passo "óbvio" | o computador não completa o que faltou |
| Repetição sem condição de parada | a receita que diz "mexa" e nunca diz até quando |

---

Próximo: [Módulo 00 — Preparação](../modulo-00-preparacao/)
