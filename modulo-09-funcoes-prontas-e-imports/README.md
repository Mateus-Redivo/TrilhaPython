# Módulo 09 — Funções prontas e imports

No módulo 08 você aprendeu a escrever as suas funções. Só que boa parte do que você precisa **já
está escrita**: raiz quadrada, sorteio, data de hoje. Quem programa bem não é quem escreve tudo do
zero, é quem sabe o que já existe e como pedir.

Este módulo é sobre isso: usar o que vem com o Python, e também separar o **seu** código em mais de
um arquivo.

## Objetivos de aprendizagem

Ao final deste módulo você será capaz de:

- [ ] Diferenciar função pronta, método e função de módulo pela forma de chamar
- [ ] Usar `abs`, `round`, `min`, `max`, `sum`, `sorted` e `enumerate`
- [ ] Importar um módulo com `import`, `from ... import` e `as`, e dizer a diferença
- [ ] Usar o que há de mais comum em `math`, `random` e `datetime`
- [ ] Criar um arquivo com funções suas e importá-lo em outro
- [ ] Explicar para que serve `if __name__ == "__main__":`
- [ ] Descobrir sozinho o que uma função faz, com `help()`

## Pré-requisitos

[Módulo 08 — Funções](../modulo-08-funcoes/) concluído. Você precisa estar à vontade com
parâmetro, argumento e `return`: toda função pronta funciona exatamente assim.

## Conceito

### O problema: reescrever o que já existe

```python
maior = notas[0]
for nota in notas:
    if nota > maior:
        maior = nota
```

Você escreveu isso no módulo 06, e foi bom ter escrito: agora sabe como funciona. Mas no dia a dia
é uma linha:

```python
maior = max(notas)
```

Menos código é menos lugar para errar.

Então por que a trilha manda fazer na mão? Porque o objetivo do exercício é a **lógica**, não o
resultado. Quem só chamou `sorted()` não sabe ordenar. O [módulo 18](../modulo-18-bibliotecas-e-mercado/)
volta a essa conversa.

### De onde vem cada função

```mermaid
flowchart TD
    Q{"De onde vem a função?"}
    Q -->|"Já vem ligada no Python"| A["Função pronta<br>len(nomes)"]
    Q -->|"Pertence a um valor"| B["Método<br>nome.upper()"]
    Q -->|"Mora num módulo"| C["Função de módulo<br>math.sqrt(16)<br>(precisa de import)"]
    Q -->|"Você escreveu"| D["Sua função<br>calcular_media(notas)"]
```

A forma de escrever diz de onde a função vem. `len(texto)` se escreve sozinha. `texto.upper()` vem
depois do ponto, grudada no valor. `math.sqrt(16)` também usa ponto, mas o que vem antes é o
**nome do módulo**.

### As funções prontas que você mais vai usar

| Função | O que devolve | Exemplo | Resultado |
| --- | --- | --- | --- |
| `len` | quantidade de itens | `len([7, 8, 9])` | `3` |
| `sum` | soma | `sum([7, 8, 9])` | `24` |
| `min` / `max` | menor / maior | `max(4, 9, 2)` | `9` |
| `abs` | o número sem o sinal | `abs(-5)` | `5` |
| `round` | o número arredondado | `round(7.456, 1)` | `7.5` |
| `sorted` | uma **nova** lista ordenada | `sorted([3, 1, 2])` | `[1, 2, 3]` |
| `type` | o tipo do valor | `type(3.5)` | `<class 'float'>` |

**Cuidado com o `round`.** No meio exato, ele arredonda para o número **par**:

```python
round(2.5)      # 2, e não 3
round(3.5)      # 4
```

Para mostrar um valor com duas casas na tela, continue usando a f-string: `f"{preco:.2f}"`.

### `enumerate`: o item e a posição juntos

```python
alunos = ["Ana", "Bruno", "Carla"]

for posicao, nome in enumerate(alunos, start=1):
    print(f"{posicao}. {nome}")
```

Ele substitui o `for i in range(len(alunos))` quando você quer os dois: o número e o item. O
`start=1` faz a contagem começar em 1, que é como as pessoas contam.

### `import`: pegar uma caixa de ferramentas

Um **módulo** é um arquivo `.py` cheio de funções prontas. O Python já vem com muitos deles, mas
não carrega todos de uma vez: você pede o que vai usar.

```python
import math

print(math.sqrt(16))        # 4.0
print(math.pi)              # 3.141592653589793
```

| Forma | Como se usa depois | Quando usar |
| --- | --- | --- |
| `import math` | `math.sqrt(16)` | o padrão: fica claro de onde veio |
| `from math import sqrt` | `sqrt(16)` | quando usa poucas funções, muitas vezes |
| `import datetime as dt` | `dt.date.today()` | para encurtar um nome comprido |
| `from math import *` | `sqrt(16)` | **evite**: traz tudo e ninguém sabe de onde veio |

Os `import` ficam **no topo do arquivo**, antes de todo o resto.

### `math`: contas que os operadores não fazem

| Chamada | O que faz | Resultado |
| --- | --- | --- |
| `math.sqrt(25)` | raiz quadrada | `5.0` |
| `math.floor(7.9)` | arredonda para baixo | `7` |
| `math.ceil(7.1)` | arredonda para cima | `8` |
| `math.pi` | o número pi (é um valor, sem parênteses) | `3.14159...` |

`math.ceil` resolve um problema comum: 17 alunos em grupos de 5 dão `math.ceil(17 / 5)`, ou seja,
4 grupos.

### `random`: sorteios

```python
import random

random.randint(1, 6)                    # um dado: de 1 a 6, COM o 6
random.choice(["pedra", "papel"])       # um item da lista
random.shuffle(cartas)                  # embaralha a própria lista (devolve None)
```

Repare que `randint(1, 6)` **inclui** o 6, diferente do `range(1, 6)`.

Cada execução sorteia um valor diferente. Para testar um programa, fixe a sequência com
`random.seed(42)`.

### `datetime`: datas

```python
from datetime import date

hoje = date.today()
natal = date(hoje.year, 12, 25)
print((natal - hoje).days)      # quantos dias faltam (negativo se já passou)
```

### `time`: medir e esperar

```python
import time

inicio = time.perf_counter()     # marca o relógio
time.sleep(1)                    # espera 1 segundo
print(f"{time.perf_counter() - inicio:.1f} s")
```

A diferença entre duas marcas de `perf_counter()` diz quanto um trecho demorou. O
[módulo 14](../modulo-14-algoritmos-de-ordenacao/) usa isso para comparar algoritmos.

### Seu próprio módulo

Se um arquivo `ferramentas.py` está na mesma pasta do seu programa, ele é um módulo:

```python
# ferramentas.py
def dobrar(numero):
    return numero * 2
```

```python
# programa.py
import ferramentas

print(ferramentas.dobrar(5))    # 10
```

```mermaid
flowchart LR
    P["programa.py<br>import ferramentas"] -->|"pede"| F["ferramentas.py<br>def dobrar"]
    F -->|"empresta as funções"| P
    P -->|"import math"| M["math<br>(vem com o Python)"]
```

### `if __name__ == "__main__":`

Ao importar um arquivo, o Python **executa o arquivo inteiro**. Se `ferramentas.py` tiver um
`print` solto, ele aparece no meio do programa que só queria a função.

```python
def dobrar(numero):
    return numero * 2


if __name__ == "__main__":
    print(dobrar(5))    # só roda em: python ferramentas.py
```

Em palavras: "faça isto somente se **este** arquivo foi o que mandaram rodar".

### `help()`: o manual já está instalado

```python
help(round)             # explica a função
help(str.upper)         # explica um método
```

No modo interativo (digite `python` no terminal), `dir(math)` lista tudo o que o módulo tem. Saia
com `exit()`.

## Exemplos guiados

| Arquivo | O que mostra |
| --- | --- |
| [exemplos/01_funcoes_prontas.py](exemplos/01_funcoes_prontas.py) | as funções que já vêm ligadas, e o `enumerate` |
| [exemplos/02_import_e_math.py](exemplos/02_import_e_math.py) | as formas de importar, usando `math` |
| [exemplos/03_random_e_datas.py](exemplos/03_random_e_datas.py) | sorteios e contas com datas |
| [exemplos/04_meu_modulo.py](exemplos/04_meu_modulo.py) | importar o [ferramentas.py](exemplos/ferramentas.py) ao lado |

Para rodar qualquer um deles:

```bash
cd modulo-09-funcoes-prontas-e-imports/exemplos
python 01_funcoes_prontas.py
```

## Exercícios

1. [EXERCICIO-01-relatorio-com-funcoes-prontas.md](exercicios/EXERCICIO-01-relatorio-com-funcoes-prontas.md)
   (nível 1): um relatório de notas sem escrever nenhum acumulador.
2. [EXERCICIO-02-sorteios-e-medidas.md](exercicios/EXERCICIO-02-sorteios-e-medidas.md)
   (nível 2): usar `math` e `random` num programa com menu.
3. [EXERCICIO-03-minha-biblioteca.md](exercicios/EXERCICIO-03-minha-biblioteca.md)
   (nível 3): separar um programa em dois arquivos.

## Auto-avaliação

- [ ] Sei dizer, olhando uma chamada, se é função pronta, método ou função de módulo
- [ ] Sei por que `sorted(lista)` e `lista.sort()` não são a mesma coisa
- [ ] Escolho entre `import math` e `from math import sqrt` sabendo o motivo
- [ ] Sei que `random.randint(1, 6)` inclui o 6
- [ ] Criei um módulo meu e importei em outro arquivo
- [ ] Sei explicar `if __name__ == "__main__":` com as minhas palavras

## Erros comuns

| Erro | O que está acontecendo |
| --- | --- |
| `NameError: name 'sqrt' is not defined` | faltou o `import`, ou você fez `import math` e esqueceu o `math.` |
| `ModuleNotFoundError: No module named 'ferramentas'` | o arquivo não está na mesma pasta, ou o nome está diferente |
| `AttributeError: module 'math' has no attribute 'raiz'` | essa função não existe no módulo; confira com `dir(math)` |
| `AttributeError: module 'random' has no attribute 'randint' (consider renaming ...)` | **o seu** arquivo se chama `random.py` e tomou o lugar do módulo; renomeie |
| `ValueError: expected a nonnegative input, got -1.0` | `math.sqrt` não aceita número negativo |
| `TypeError: 'int' object is not callable` | você criou uma variável chamada `sum`, `max` ou `len` e escondeu a função |
| `cartas = random.shuffle(cartas)` vira `None` | `shuffle` mexe na própria lista; não atribua o resultado |

---

Anterior: [Módulo 08 — Funções](../modulo-08-funcoes/) | Próximo: [Módulo 10 — Matrizes](../modulo-10-matrizes/)
