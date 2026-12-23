# Módulo 18 — Bibliotecas e o mundo real

A trilha terminou com um sistema seu, feito quase todo à mão. Fora daqui, quase ninguém escreve um
algoritmo de ordenação ou uma média com acumulador: usa o que já existe. Este módulo mostra o que
existe, como instalar o que não vem junto e para onde dá para ir depois.

> **Este módulo é complementar.** Não vale nota e o projeto integrador não depende dele.

## Objetivos de aprendizagem

Ao final deste módulo você será capaz de:

- [ ] Diferenciar biblioteca padrão de pacote de terceiros
- [ ] Usar `statistics` e `csv` com a documentação ao lado
- [ ] Explicar por que a trilha fez tudo na mão e decidir quando usar o pronto
- [ ] Dizer o que faz o `pip`, o que é o PyPI e para que serve um ambiente virtual
- [ ] Escolher um caminho de estudo com um próximo passo concreto

## Pré-requisitos

[Módulo 17 — Projeto integrador](../modulo-17-projeto-integrador/) concluído. O `import` você já
conhece do [módulo 09](../modulo-09-funcoes-prontas-e-imports/), e os arquivos, do
[módulo 13](../modulo-13-arquivos/).

## Conceito

### Três origens de código

```mermaid
flowchart LR
    P["Seu programa"]
    P -->|"import"| S["Seus módulos<br>validacoes.py"]
    P -->|"import"| B["Biblioteca padrão<br>vem com o Python"]
    P -->|"pip install, depois import"| T["Pacotes de terceiros<br>baixados do PyPI"]
```

A **biblioteca padrão** já está no seu computador. Um **pacote de terceiros** foi escrito por outra
pessoa ou empresa, e você precisa instalar.

### Mais da biblioteca padrão

| Módulo | Para quê | Onde você já viu |
| --- | --- | --- |
| `random`, `math` | sorteios e contas | módulo 09 |
| `datetime`, `time` | datas e medição de tempo | módulo 09 |
| `json`, `pathlib` | salvar dados e montar caminhos | módulo 13 |
| `statistics` | média, mediana, moda | aqui |
| `csv` | arquivos que as planilhas abrem | aqui |

```python
import statistics

notas = [8.0, 6.0, 9.0, 6.0]
statistics.mean(notas)      # 7.25: média
statistics.median(notas)    # 7.0: o valor do meio
statistics.mode(notas)      # 6.0: o que mais se repete
```

```python
import csv

with open("notas.csv", "w", encoding="utf-8", newline="") as arquivo:
    escritor = csv.writer(arquivo, delimiter=";")
    escritor.writerow(["nome", "nota"])
    escritor.writerow(["Ana", 8.5])
```

O `newline=""` evita linhas em branco no Windows. O `;` é o separador que o Excel em português
espera.

### Na mão ou pronto?

| A trilha fez | No dia a dia | O que fazer na mão ensinou |
| --- | --- | --- |
| Bubble, Selection, Insertion (módulo 14) | `sorted()`, `.sort()` | comparar, trocar e medir custo |
| Matriz com laço aninhado (módulo 10) | NumPy | índice e dimensão |
| Média com acumulador (módulo 05) | `statistics.mean()` | acumulação |
| Procurar com laço (módulo 06) | `in`, `.index()` | percorrer e parar |
| Validar com `while` e `try` (módulo 12) | validadores prontos de um framework | o caminho do erro |

A diferença entre quem **usa** a ferramenta e quem **depende** dela é ter feito uma vez na mão. Agora
que você fez, use o pronto sem culpa.

### `pip` e o PyPI

O **PyPI** ([pypi.org](https://pypi.org/)) é o repositório público de pacotes Python. O `pip` é o
programa que baixa de lá:

```bash
python -m pip install nome-do-pacote
python -m pip list
```

### Ambiente virtual

Dois projetos no mesmo computador podem precisar de versões diferentes do mesmo pacote. O
**ambiente virtual** é uma pasta com os pacotes de **um** projeto só.

```mermaid
flowchart TD
    PC["Seu computador<br>um Python instalado"] --> A["projeto-a/.venv<br>pacotes do projeto A"]
    PC --> B["projeto-b/.venv<br>pacotes do projeto B"]
```

```bash
python -m venv .venv
```

Depois **ative**. No Windows, pelo PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

No Prompt de Comando (`cmd`), que não tem esse bloqueio:

```bash
.venv\Scripts\activate.bat
```

No Linux e no macOS:

```bash
source .venv/bin/activate
```

Com o ambiente ativo, o terminal mostra `(.venv)` no começo da linha, e o `pip` instala só ali.
`deactivate` sai. Se o PowerShell recusar o script, é a política de execução do computador: no seu,
dá para liberar para o seu usuário com
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`; no da escola, peça ajuda.

Para outra pessoa instalar o mesmo que você:

```bash
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

O `.venv` **não** vai para o Git. O `requirements.txt` vai.

### Antes de instalar qualquer coisa

- **Confira o nome letra por letra.** Há pacotes maliciosos com nomes quase iguais aos famosos.
- **Olhe a data da última versão** e se há documentação.
- **Pergunte se o problema existe.** É a mesma regra do módulo 15: não resolva o que você não tem.
- **No computador da escola ou do trabalho**, peça autorização.

### O que se usa em cada área

Lista revisada em **dezembro de 2026**. Este trecho envelhece rápido: confira antes de escolher.

| Área | Exemplos de bibliotecas | O que dá para fazer |
| --- | --- | --- |
| Web e APIs | [FastAPI](https://fastapi.tiangolo.com/), [Django](https://www.djangoproject.com/), [Flask](https://flask.palletsprojects.com/) | sites e serviços |
| Dados e gráficos | [NumPy](https://numpy.org/), [pandas](https://pandas.pydata.org/), [Matplotlib](https://matplotlib.org/) | analisar tabelas e desenhar gráficos |
| Automação | [Requests](https://requests.readthedocs.io/), [openpyxl](https://openpyxl.readthedocs.io/), [Playwright](https://playwright.dev/python/) | baixar dados, preencher planilhas, controlar o navegador |
| Testes e qualidade | [pytest](https://docs.pytest.org/), [Ruff](https://docs.astral.sh/ruff/) | conferir o código automaticamente |
| Jogos | [pygame-ce](https://pyga.me/) | jogos com janela e imagem |

### Escolha uma direção

| Se você gostou de... | Próximo passo |
| --- | --- |
| Ver o programa responder a alguém | faça o tutorial do Flask com o seu projeto |
| Contas, notas e tabelas | leia um `.csv` com pandas e faça um gráfico |
| Se livrar de tarefa repetitiva | automatize uma planilha que você preenche à mão |
| Jogos | refaça um jogo de [projetos/](../projetos/) com janela |
| Ter certeza de que funciona | escreva testes com pytest para um sistema seu |

Uma direção por vez. Termine um programa pequeno antes de trocar.

## Exemplos guiados

| Arquivo | O que mostra |
| --- | --- |
| [exemplos/01_statistics.py](exemplos/01_statistics.py) | média, mediana e moda |
| [exemplos/02_csv.py](exemplos/02_csv.py) | gravar e ler um arquivo de planilha |
| [exemplos/03_na_mao_ou_pronto.py](exemplos/03_na_mao_ou_pronto.py) | Bubble Sort ao lado de `sorted()`, medindo o tempo |

```bash
cd modulo-18-bibliotecas-e-mercado/exemplos
python 01_statistics.py
```

## Exercícios

1. [EXERCICIO-01-estatisticas-da-turma.md](exercicios/EXERCICIO-01-estatisticas-da-turma.md) (nível 1)
2. [EXERCICIO-02-planilha-de-notas.md](exercicios/EXERCICIO-02-planilha-de-notas.md) (nível 2)
3. [EXERCICIO-03-exportando-o-estoque.md](exercicios/EXERCICIO-03-exportando-o-estoque.md) (nível 3)

## Auto-avaliação

- [ ] Sei dizer se um `import` precisa de `pip install` antes
- [ ] Sei explicar por que ter escrito o Bubble Sort valeu a pena
- [ ] Sei para que serve um ambiente virtual
- [ ] Sei o que conferir antes de instalar um pacote
- [ ] Escolhi uma direção e anotei o próximo passo

## Erros comuns

| Erro | O que está acontecendo |
| --- | --- |
| `ModuleNotFoundError: No module named '...'` | o pacote não foi instalado, ou foi instalado fora do ambiente virtual ativo |
| `statistics.StatisticsError: mean requires at least one data point` | a lista está vazia; teste antes |
| `AttributeError: module 'statistics' has no attribute 'mean'` | o **seu** arquivo se chama `statistics.py`; renomeie |
| CSV com uma linha em branco entre as outras | faltou `newline=""` no `open` |
| Excel mostra tudo numa coluna só | o separador esperado é `;` |
| A pasta `.venv` foi parar no Git | inclua `.venv/` no `.gitignore` |

---

Anterior: [Módulo 17 — Projeto integrador](../modulo-17-projeto-integrador/) | [Voltar ao início](../README.md)
