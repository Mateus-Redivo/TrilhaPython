# Lógica de Programação com Python

Uma trilha de estudo do zero até um sistema completo, feita para ser percorrida **em ordem**. Cada
módulo é uma aula: a explicação mora no `README.md`, os exemplos rodáveis em `exemplos/` e os
enunciados em `exercicios/`. As respostas ficam em [gabaritos/](gabaritos/), longe dos enunciados,
de propósito.

**Nunca programou antes?** Leia a [introdução](modulo-00-introducao/), depois vá ao [Guia do aluno](GUIA-DO-ALUNO.md): instalar o Python, rodar
o primeiro arquivo e como estudar cada módulo.

---

## A trilha

```mermaid
flowchart TD
    I["Introdução · em linguagem simples"] --> M00["00 · Preparação"]

    subgraph F ["Fundamentos"]
        direction LR
        M01["01 · Tipos e variáveis"] --> M02["02 · Operadores"] --> M03["03 · Entrada e saída"] --> M04["04 · Condicionais"] --> M05["05 · Laços"]
    end

    subgraph D ["Dados e organização"]
        direction LR
        M06["06 · Listas"] --> M07["07 · Strings"] --> M08["08 · Funções"] --> M09["09 · Funções prontas e imports"] --> M10["10 · Matrizes"]
        M10 -.-> M11["11 · Tuplas e dicionários<br>(opcional)"]
    end

    subgraph R ["Robustez e algoritmos"]
        direction LR
        M12["12 · Tratamento de erros"] --> M13["13 · Arquivos"] --> M14["14 · Ordenação"] --> M15["15 · Leitura e refatoração"]
    end

    subgraph C ["Fechamento"]
        direction LR
        M16["16 · Estudo de caso CRUD"] --> M17["17 · Projeto integrador"]
        M17 -.-> M18["18 · Bibliotecas e o mundo real<br>(complementar)"]
    end

    M00 --> F --> D --> R --> C
```

---

## Módulos

| # | Módulo | O que você sai sabendo |
| --- | --- | --- |
| Introdução | **[A trilha em linguagem simples](modulo-00-introducao/)** | o que é algoritmo e o que o Python faz, sem computador |
| 00 | **[Preparação](modulo-00-preparacao/)** | instalar Python, usar o VS Code, rodar o primeiro `.py` |
| 01 | **[Tipos e variáveis](modulo-01-tipos-e-variaveis/)** | guardar valores e saber com que tipo de dado você está lidando |
| 02 | **[Operadores](modulo-02-operadores/)** | calcular, comparar e combinar condições |
| 03 | **[Entrada e saída](modulo-03-entrada-e-saida/)** | conversar com o usuário: `input`, `print`, f-strings e conversões |
| 04 | **[Condicionais](modulo-04-condicionais/)** | fazer o programa decidir, com `if/elif/else` e `match/case` |
| 05 | **[Laços de repetição](modulo-05-lacos-de-repeticao/)** | repetir sem copiar e colar: `while`, `for`, `range`, acumuladores |
| 06 | **[Listas](modulo-06-listas/)** | guardar muitos valores em uma variável só |
| 07 | **[Strings](modulo-07-strings/)** | tratar texto: buscar, fatiar, comparar e transformar |
| 08 | **[Funções](modulo-08-funcoes/)** | escrever uma vez e reaproveitar; parâmetros, retorno e escopo |
| 09 | **[Funções prontas e imports](modulo-09-funcoes-prontas-e-imports/)** | usar o que já vem com o Python e dividir o programa em arquivos |
| 10 | **[Matrizes](modulo-10-matrizes/)** | listas de listas para representar tabelas e grades |
| 11 | **[Tuplas e dicionários](modulo-11-tuplas-e-dicionarios/)** | **opcional**: agrupar valores e guardar informações por nome |
| 12 | **[Tratamento de erros](modulo-12-tratamento-de-erros/)** | impedir que uma digitação errada derrube o programa |
| 13 | **[Gravar e ler arquivos](modulo-13-arquivos/)** | fazer os dados sobreviverem ao fechar o programa |
| 14 | **[Algoritmos de ordenação](modulo-14-algoritmos-de-ordenacao/)** | Bubble, Selection, Insertion e Quick Sort por dentro |
| 15 | **[Leitura e refatoração](modulo-15-leitura-e-refatoracao/)** | ler código dos outros e melhorar o seu sem quebrá-lo |
| 16 | **[Estudo de caso CRUD](modulo-16-estudo-de-caso-crud/)** | um sistema completo, comentado linha a linha |
| 17 | **[Projeto integrador](modulo-17-projeto-integrador/)** | seu próprio sistema, do enunciado à entrega |
| 18 | **[Bibliotecas e o mundo real](modulo-18-bibliotecas-e-mercado/)** | **complementar**: o que usar depois da trilha e para onde ir |

---

## Além da trilha

| Pasta | Para que serve |
| --- | --- |
| [gabaritos/](gabaritos/) | resoluções comentadas de todos os exercícios |
| [revisoes/](revisoes/) | três exercícios ao fim de cada bloco, misturando os módulos dele |
| [banco-de-exercicios/](banco-de-exercicios/) | prática extra por nível, quando um módulo não bastou |
| [curiosidades/](curiosidades/) | cores no terminal, limpar a tela, animações: opcional e divertido |
| [projetos/](projetos/) | jogos e calculadoras (desafios opcionais, e os mais divertidos) |
| [material-apoio/](material-apoio/) | [resumo de sintaxe](material-apoio/resumo-sintaxe.md), [guia de comentários](material-apoio/guia-de-comentarios.md) e [rubrica de avaliação](material-apoio/rubrica-avaliacao.md) |
| [apendice-padroes-de-projeto/](apendice-padroes-de-projeto/) | fora do escopo de lógica básica; só depois do módulo 17 |

Documentos de referência: [Guia do aluno](GUIA-DO-ALUNO.md) · [Glossário](GLOSSARIO.md)

---

## Como estudar

1. **Leia o README do módulo inteiro** antes de abrir qualquer `.py`. A aula está lá.
2. **Rode os exemplos na ordem numerada** e faça o *Experimento* que fecha cada arquivo. Mexer no
   código ensina o que ler não ensina.
3. **Faça os exercícios sem gabarito.** Vinte minutos travado valem mais que a resposta pronta.
4. **Marque a auto-avaliação** no fim do README. Caixinha em branco é sinal de voltar, não de seguir.

Um módulo por sessão de estudo. Dois no mesmo dia rende menos do que parece: o segundo depende do
primeiro estar assentado.

## Estrutura de cada módulo

```text
modulo-NN-nome/
├── README.md     <- a aula: objetivos, conceito, erros comuns
├── exemplos/     <- códigos para rodar, na ordem numerada
└── exercicios/   <- enunciados em três níveis: fixação, aplicação, desafio
```

A introdução não tem exemplos, o módulo 00 tem só dois exercícios e o 17 troca exemplos e
exercícios por propostas de projeto.

## Para quem é

Para quem nunca programou, e para quem já copiou código pronto e quer entender o que ele faz. Não
há pré-requisito além de saber usar o computador.

## Requisitos

Python **3.14 ou superior**. O mínimo absoluto para o material rodar é a 3.10, por causa do
`match/case` do módulo 04, mas instale a versão mais recente, que é a usada em aula.

Nenhuma biblioteca externa é necessária na trilha principal (o módulo 18 explica como instalar uma,
sem exigir); a única exceção é o NumPy, opcional,
na seção "Para ir além" do módulo 10.

Como avaliar e ser avaliado: [rubrica de avaliação](material-apoio/rubrica-avaliacao.md).

---

## Sobre

Material de aula de lógica de programação, mantido por
[Mateus Redivo](https://github.com/Mateus-Redivo). Use, adapte e leve para a sua turma.

## Licença

- **Conteúdo** (textos, exercícios e materiais didáticos): [CC BY-NC-SA 4.0](LICENSE-CONTEUDO.md). Uso e adaptação livres com crédito, sem fins comerciais, e compartilhando sob a mesma licença.
- **Código** (exemplos e scripts): [MIT](LICENSE).

Autor: [Mateus Redivo](https://github.com/Mateus-Redivo).
