# Módulo 13 — Gravar e ler arquivos

Todo programa que você fez até aqui esquece tudo quando fecha. Cadastrou dez alunos, saiu, abriu de
novo: lista vazia. Para os dados **ficarem**, eles precisam ir para um arquivo.

## Objetivos de aprendizagem

Ao final deste módulo você será capaz de:

- [ ] Abrir um arquivo com `with open(...)` e dizer por que usar `with`
- [ ] Escolher entre os modos `"r"`, `"w"` e `"a"`
- [ ] Gravar e ler texto linha por linha
- [ ] Tratar o arquivo que ainda não existe
- [ ] Guardar registros e carregá-los de volta
- [ ] Explicar onde o arquivo é criado

## Pré-requisitos

[Módulo 12 — Tratamento de erros](../modulo-12-tratamento-de-erros/) concluído: o `try/except` é
peça obrigatória aqui.

## Conceito

### Abrir, usar, fechar

```python
with open("notas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Ana;8.5\n")
```

O `with` **fecha o arquivo sozinho** quando o bloco termina, mesmo se der erro no meio.

| Modo | Para quê | Se o arquivo não existe | Se já existe |
| --- | --- | --- | --- |
| `"r"` | ler | `FileNotFoundError` | lê |
| `"w"` | gravar | cria | **apaga tudo** e grava |
| `"a"` | acrescentar | cria | escreve no fim |

**Cuidado com o `"w"`:** o conteúdo antigo some no instante em que o arquivo é aberto, antes de
você escrever qualquer coisa.

Escreva sempre `encoding="utf-8"`. Sem ele, no Windows os acentos podem sair trocados.

### Escrever

`write` recebe **texto** e não pula linha sozinho:

```python
arquivo.write(f"{nota}\n")      # número vira texto, e o \n quebra a linha
```

### Ler

```python
with open("notas.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        linha = linha.strip()       # tira o \n do fim
        print(linha)
```

`arquivo.read()` devolve o arquivo inteiro num texto só.

### O arquivo que ainda não existe

Na primeira execução não há nada para ler, e isso não é um problema:

```python
try:
    with open("notas.txt", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()
except FileNotFoundError:
    conteudo = ""
```

### O ciclo de um programa que lembra

```mermaid
flowchart LR
    A["Programa abre"] --> B{"O arquivo existe?"}
    B -->|"sim"| C["Carregar para a lista"]
    B -->|"não"| D["Começar com lista vazia"]
    C --> E["Usar o programa"]
    D --> E
    E --> F["Salvar a lista no arquivo"]
    F --> G["Fechar"]
```

### Registros: um por linha

```python
# gravar
arquivo.write(f"{aluno[0]};{aluno[1]}\n")        # aluno = ["Ana", 8.5]

# ler
nome, nota = linha.strip().split(";")
aluno = [nome, float(nota)]
```

Numa matriz, `for nome, nota in alunos:` separa as duas colunas de cada linha, como o
`enumerate` faz com posição e item.

Tudo o que sai do arquivo é texto: converta os números, como no `input()`. E não use como
separador um sinal que possa aparecer dentro do dado.

### Onde o arquivo é criado

Um nome sem pasta, como `"notas.txt"`, é criado na **pasta em que o terminal está**, que nem sempre
é a pasta do seu `.py`. Se o arquivo "sumiu", é quase sempre isso. Para gravar sempre ao lado do
programa:

```python
from pathlib import Path

CAMINHO = Path(__file__).parent / "notas.txt"
```

`__file__` é o caminho do próprio programa.

### Para saber que existe: JSON

O módulo `json` grava uma lista inteira (até uma matriz), sem você montar as linhas:

```python
import json

with open("alunos.json", "w", encoding="utf-8") as arquivo:
    json.dump(alunos, arquivo, ensure_ascii=False, indent=2)

with open("alunos.json", "r", encoding="utf-8") as arquivo:
    alunos = json.load(arquivo)
```

## Exemplos guiados

| Arquivo | O que mostra |
| --- | --- |
| [exemplos/01_escrever_e_ler.py](exemplos/01_escrever_e_ler.py) | `"w"`, `"a"`, `"r"` e o `with` |
| [exemplos/02_arquivo_que_nao_existe.py](exemplos/02_arquivo_que_nao_existe.py) | tratar a primeira execução |
| [exemplos/03_registros_e_json.py](exemplos/03_registros_e_json.py) | salvar e carregar uma lista de registros |

Para rodar qualquer um deles:

```bash
cd modulo-13-arquivos/exemplos
python 01_escrever_e_ler.py
```

Os exemplos criam arquivos na própria pasta. Abra-os no editor para ver o que foi gravado.

## Exercícios

1. [EXERCICIO-01-diario.md](exercicios/EXERCICIO-01-diario.md) (nível 1): acrescentar e listar anotações.
2. [EXERCICIO-02-contatos.md](exercicios/EXERCICIO-02-contatos.md) (nível 2): uma agenda que sobrevive ao fechar.
3. [EXERCICIO-03-estoque-persistente.md](exercicios/EXERCICIO-03-estoque-persistente.md) (nível 3): estoque em JSON, à prova de arquivo estragado.

## Auto-avaliação

- [ ] Sei o que acontece com o conteúdo ao abrir em `"w"`
- [ ] Sei por que o número lido do arquivo precisa de `int()` ou `float()`
- [ ] Sei tratar a primeira execução sem o programa quebrar
- [ ] Sei dizer em que pasta o meu arquivo foi parar

## Erros comuns

| Erro | O que está acontecendo |
| --- | --- |
| `FileNotFoundError: [Errno 2] No such file or directory: 'notas.txt'` | abriu em `"r"` um arquivo que não existe, ou o terminal está em outra pasta |
| `TypeError: write() argument must be str, not int` | `write` só aceita texto; use f-string |
| Tudo sai numa linha só | faltou o `\n` |
| O arquivo ficou vazio | foi aberto em `"w"` de novo, quando a intenção era `"a"` |
| Acentos trocados | faltou `encoding="utf-8"` na gravação ou na leitura |
| `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)` | o arquivo `.json` está vazio ou estragado |

---

Anterior: [Módulo 12 — Tratamento de erros](../modulo-12-tratamento-de-erros/) | Próximo: [Módulo 14 — Algoritmos de ordenação](../modulo-14-algoritmos-de-ordenacao/)
