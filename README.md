# Lógica de Programação com Python

Bem-vindo! Este repositório é uma trilha de **lógica de programação** com Python, do zero até um sistema completo. Ele foi organizado como uma **sequência de módulos**: cada módulo é uma aula autocontida, com teoria, exemplos, exercícios e um checklist para você saber se está pronto para avançar.

## Público-alvo

Para quem nunca programou, e para quem já copiou código pronto e quer entender o que ele faz.

## Requisitos

Python **3.14 ou superior**. O mínimo absoluto para o material rodar é a 3.10, por causa do
`match/case` do módulo 04, mas instale a versão mais recente, que é a usada em aula.

Nenhuma biblioteca externa é necessária na trilha principal (o módulo 18 explica como instalar uma,
sem exigir); a única exceção é o NumPy, opcional,
na seção "Para ir além" do módulo 10.

**Conhecimento prévio:** nenhum, além de saber usar o computador.

## Como estudar com este repositório

1. **Comece pela [introdução](modulo-00-introducao/) e siga a ordem das pastas.** A introdução explica, com analogias do dia a dia, os termos que aparecem em toda a trilha. Cada módulo assume que você concluiu o anterior.
2. Em cada módulo, **leia o README primeiro** (a teoria), depois **rode os exemplos** de `exemplos/`, na ordem numerada, fazendo o *Experimento* que fecha cada arquivo, e só então **faça os exercícios** de `exercicios/`.
3. Use o **checklist de auto-avaliação** no fim de cada módulo. Se algum item falhar, revise antes de seguir.
4. Só consulte a pasta [gabaritos/](gabaritos/) **depois de tentar de verdade**. Errar tentando ensina mais do que ler a resposta.
5. Nunca programou antes? Comece pelo [Guia do aluno](GUIA-DO-ALUNO.md).

Um módulo por sessão de estudo. Dois no mesmo dia rende menos do que parece: o segundo depende do primeiro estar assentado.

## A trilha de aprendizagem

O fluxograma mostra a trilha inteira, agrupada por fase. Cada seta quer dizer "o que vem depois assume que você concluiu o anterior".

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

| Módulo | Tema | O que você vai aprender |
| --- | --- | --- |
| [Introdução](modulo-00-introducao/) | A trilha em linguagem simples | O que é algoritmo e o que o Python faz, sem computador |
| [00](modulo-00-preparacao/) | Preparação | Instalar Python, usar o VS Code, rodar o primeiro `.py` |
| [01](modulo-01-tipos-e-variaveis/) | Tipos e variáveis | Guardar valores e saber com que tipo de dado você está lidando |
| [02](modulo-02-operadores/) | Operadores | Calcular, comparar e combinar condições |
| [03](modulo-03-entrada-e-saida/) | Entrada e saída | Conversar com o usuário: `input`, `print`, f-strings e conversões |
| [04](modulo-04-condicionais/) | Condicionais | Fazer o programa decidir, com `if/elif/else` e `match/case` |
| [05](modulo-05-lacos-de-repeticao/) | Laços de repetição | Repetir sem copiar e colar: `while`, `for`, `range`, acumuladores |
| [06](modulo-06-listas/) | Listas | Guardar muitos valores em uma variável só |
| [07](modulo-07-strings/) | Strings | Tratar texto: buscar, fatiar, comparar e transformar |
| [08](modulo-08-funcoes/) | Funções | Escrever uma vez e reaproveitar; parâmetros, retorno e escopo |
| [09](modulo-09-funcoes-prontas-e-imports/) | Funções prontas e imports | Usar o que já vem com o Python e dividir o programa em arquivos |
| [10](modulo-10-matrizes/) | Matrizes | Listas de listas para representar tabelas e grades |
| [11](modulo-11-tuplas-e-dicionarios/) | Tuplas e dicionários | **Opcional**: agrupar valores e guardar informações por nome |
| [12](modulo-12-tratamento-de-erros/) | Tratamento de erros | Impedir que uma digitação errada derrube o programa |
| [13](modulo-13-arquivos/) | Gravar e ler arquivos | Fazer os dados sobreviverem ao fechar o programa |
| [14](modulo-14-algoritmos-de-ordenacao/) | Algoritmos de ordenação | Bubble, Selection, Insertion e Quick Sort por dentro |
| [15](modulo-15-leitura-e-refatoracao/) | Leitura e refatoração | Ler código dos outros e melhorar o seu sem quebrá-lo |
| [16](modulo-16-estudo-de-caso-crud/) | Estudo de caso CRUD | Um sistema completo, comentado linha a linha |
| [17](modulo-17-projeto-integrador/) | Projeto integrador | Seu próprio sistema, do enunciado à entrega |
| [18](modulo-18-bibliotecas-e-mercado/) | Bibliotecas e o mundo real | **Complementar**: o que usar depois da trilha e para onde ir |

## Revisões

Cada fase tem uma [revisão](revisoes/README.md) com três exercícios que misturam o que foi ensinado nela. Não são pré-requisito de nenhum módulo.

## Estrutura de cada módulo

```text
modulo-NN-nome/
├── README.md     <- a aula: objetivos, conceito, erros comuns
├── exemplos/     <- códigos para rodar, na ordem numerada
└── exercicios/   <- enunciados em três níveis: fixação, aplicação, desafio
```

A introdução não tem exemplos, o módulo 00 tem só dois exercícios e o 17 troca exemplos e
exercícios por propostas de projeto.

## Material de apoio

- [Guia do aluno](GUIA-DO-ALUNO.md): como instalar o Python, rodar o primeiro arquivo e estudar cada módulo.
- [GLOSSARIO.md](GLOSSARIO.md): os termos explicados em linguagem simples.
- [material-apoio/resumo-sintaxe.md](material-apoio/resumo-sintaxe.md): cola rápida da sintaxe.
- [material-apoio/guia-de-comentarios.md](material-apoio/guia-de-comentarios.md): como comentar o código.
- [material-apoio/rubrica-avaliacao.md](material-apoio/rubrica-avaliacao.md): como os exercícios são avaliados.
- [banco-de-exercicios/](banco-de-exercicios/): prática extra por nível, quando um módulo não bastou.
- [curiosidades/](curiosidades/): cores no terminal, limpar a tela, animações: opcional e divertido.
- [projetos/](projetos/): jogos e calculadoras (desafios opcionais).
- [apendice-padroes-de-projeto/](apendice-padroes-de-projeto/): fora do escopo de lógica básica; só depois do módulo 17.
- [gabaritos/](gabaritos/): resoluções comentadas dos exercícios (use com responsabilidade).

## Licença

- **Conteúdo** (textos, exercícios e materiais didáticos): [CC BY-NC-SA 4.0](LICENSE-CONTEUDO.md). Uso e adaptação livres com crédito, sem fins comerciais, e compartilhando sob a mesma licença.
- **Código** (exemplos e scripts): [MIT](LICENSE).

Autor: [Mateus Redivo](https://github.com/Mateus-Redivo).
