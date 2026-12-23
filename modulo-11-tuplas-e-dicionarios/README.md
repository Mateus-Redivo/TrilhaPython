# Módulo 11 — Tuplas e dicionários (opcional)

> **Este módulo é opcional.** Nenhum outro módulo depende dele: dá para ir do 10 direto ao 12. As
> duas partes são independentes, e cada uma cabe em uma aula.

Numa lista você pede um item pela **posição**, e pode mudar o que quiser nela. Às vezes você quer
outra coisa: um grupo de valores que **não mude**, ou achar um valor pelo **nome**. Para isso
existem a **tupla** e o **dicionário**.

| Parte | Assunto | Responde a |
| --- | --- | --- |
| [1](#parte-1--tuplas) | Tuplas | "estes valores andam juntos e não mudam" |
| [2](#parte-2--dicionários) | Dicionários | "quanto custa a caneta?", "quantos votos teve a Bia?" |

## Objetivos de aprendizagem

Ao final deste módulo você será capaz de:

- [ ] Criar tuplas, ler, fatiar e desempacotar
- [ ] Devolver mais de um valor de uma função
- [ ] Percorrer uma lista de tuplas
- [ ] Criar, ler, alterar e remover chaves de um dicionário
- [ ] Ler com segurança usando `in` e `.get()`
- [ ] Contar e somar por categoria
- [ ] Escolher entre lista, tupla e dicionário e justificar

## Pré-requisitos

[Módulo 10 — Matrizes](../modulo-10-matrizes/) concluído, com listas e funções em dia.

---

# Parte 1 — Tuplas

## Conceito

### Uma lista que não muda

```python
ponto = (3, 7)

print(ponto[0])     # 3: lê-se como lista
ponto[0] = 10       # TypeError: 'tuple' object does not support item assignment
```

Use quando os valores **andam juntos e não devem ser alterados**: uma coordenada, uma data, as cores
de um semáforo.

```python
SEMAFORO = ("vermelho", "amarelo", "verde")
data = (23, 12, 2026)
vazia = ()
um_item = (5,)          # a vírgula é obrigatória
so_numero = (5)         # isto é o número 5, não uma tupla
```

### O que dá para fazer

Tudo o que só **lê** uma lista funciona numa tupla:

| Operação | Exemplo com `t = (4, 9, 2, 9)` | Resultado |
| --- | --- | --- |
| Tamanho | `len(t)` | `4` |
| Posição | `t[-1]` | `9` |
| Fatia | `t[1:3]` | `(9, 2)` |
| Está? | `2 in t` | `True` |
| Onde? | `t.index(9)` | `1` |
| Quantas vezes? | `t.count(9)` | `2` |
| Contas | `sum(t)`, `min(t)`, `max(t)` | `24`, `2`, `9` |
| Juntar | `t + (1,)` | `(4, 9, 2, 9, 1)`, uma tupla **nova** |

O que não existe: `append`, `remove`, `sort`. Para ordenar, `sorted(t)` devolve uma **lista**.

### Converter

```python
numeros = list((1, 2, 3))       # [1, 2, 3]: agora pode mudar
congelados = tuple(numeros)     # (1, 2, 3): não muda mais
```

### Desempacotar

```python
linha, coluna = (2, 4)      # linha = 2, coluna = 4
a, b = b, a                 # a troca do módulo 01 era isto
```

```mermaid
flowchart LR
    T["(23, 12, 2026)"] --> D["dia = 23"]
    T --> M["mes = 12"]
    T --> A["ano = 2026"]
```

A quantidade de variáveis precisa bater com a de itens. É também o que o `for posicao, nome in
enumerate(...)` do módulo 09 faz a cada volta.

### Devolver mais de um valor

```python
def dividir_conta(total, pessoas):
    cada_um = total // pessoas
    sobra = total % pessoas
    return cada_um, sobra           # é uma tupla

cada_um, sobra = dividir_conta(100, 3)     # 33 e 1
```

### Lista de tuplas

```python
partidas = [("Azul", 3, 1), ("Verde", 0, 0)]

for time, feitos, sofridos in partidas:
    print(f"{time}: {feitos} x {sofridos}")
```

---

# Parte 2 — Dicionários

## Conceito

### Consultar por uma chave

```python
precos = {"caneta": 2.50, "caderno": 18.90, "mochila": 129.99}

print(precos["caderno"])    # 18.9
```

```mermaid
flowchart LR
    subgraph lista ["Lista: você pede pela POSIÇÃO"]
        L0["0"] --> V0["2.50"]
        L1["1"] --> V1["18.90"]
        L2["2"] --> V2["129.99"]
    end
    subgraph dic ["Dicionário: você pede pela CHAVE"]
        K0["'caneta'"] --> W0["2.50"]
        K1["'caderno'"] --> W1["18.90"]
        K2["'mochila'"] --> W2["129.99"]
    end
```

Cada par é uma **chave** e um **valor**. As chaves não se repetem.

Com duas listas você faria assim, e o dicionário resolve em uma linha:

```python
posicao = produtos.index("caderno")     # listas paralelas
print(valores[posicao])

print(precos["caderno"])                # dicionário
```

### Operações

| O que fazer | Como |
| --- | --- |
| Criar vazio | `precos = {}` |
| Ler | `precos["caneta"]` |
| Ler sem quebrar se não existir | `precos.get("lápis")` devolve `None`; `precos.get("lápis", 0)` devolve `0` |
| Criar ou alterar | `precos["lápis"] = 1.20` |
| Remover | `del precos["lápis"]` |
| Remover e ficar com o valor | `valor = precos.pop("caneta")` |
| Saber se a chave existe | `"caneta" in precos` |
| Quantos pares | `len(precos)` |
| Só as chaves | `precos.keys()` |
| Só os valores | `precos.values()` |

Repare que `in` olha as **chaves**, não os valores.

### Percorrer

```python
for produto in precos:                      # as chaves
    print(produto, precos[produto])

for produto, preco in precos.items():       # os dois de uma vez
    print(f"{produto}: R$ {preco:.2f}")

for produto in sorted(precos):              # em ordem alfabética
    print(produto)
```

### Contar e somar por categoria

É o uso mais comum. Para contar:

```python
votos = ["ana", "bia", "ana", "ana", "bia"]
contagem = {}

for nome in votos:
    contagem[nome] = contagem.get(nome, 0) + 1

print(contagem)     # {'ana': 3, 'bia': 2}
```

Para somar, troque o `1` pelo valor:

```python
totais[categoria] = totais.get(categoria, 0) + valor
```

### Achar o maior

```python
vencedor = ""
mais_votos = 0

for nome, quantidade in contagem.items():
    if quantidade > mais_votos:
        vencedor = nome
        mais_votos = quantidade
```

É o padrão do módulo 06, agora guardando a chave.

---

## Qual usar

| Se você tem... | Use | Exemplo |
| --- | --- | --- |
| Vários itens do mesmo tipo, que mudam | **lista** | as notas de um aluno |
| Poucos valores fixos que andam juntos | **tupla** | `(linha, coluna)` |
| Consulta ou contagem por um nome | **dicionário** | o preço por produto; votos por candidato |

## Exemplos guiados

| Arquivo | Parte | O que mostra |
| --- | --- | --- |
| [exemplos/01_tuplas.py](exemplos/01_tuplas.py) | 1 | criar, desempacotar e devolver dois valores |
| [exemplos/02_tuplas_em_uso.py](exemplos/02_tuplas_em_uso.py) | 1 | operações, conversão e lista de tuplas |
| [exemplos/03_dicionarios.py](exemplos/03_dicionarios.py) | 2 | criar, ler, alterar e remover |
| [exemplos/04_percorrendo_e_contando.py](exemplos/04_percorrendo_e_contando.py) | 2 | `.items()` e contagem |

Para rodar qualquer um deles:

```bash
cd modulo-11-tuplas-e-dicionarios/exemplos
python 01_tuplas.py
```

## Exercícios

**Parte 1, tuplas**

1. [EXERCICIO-01-coordenadas-e-trocas.md](exercicios/EXERCICIO-01-coordenadas-e-trocas.md) (nível 1)
2. [EXERCICIO-02-campeonato.md](exercicios/EXERCICIO-02-campeonato.md) (nível 2)

**Parte 2, dicionários**

3. [EXERCICIO-03-estoque-com-dicionario.md](exercicios/EXERCICIO-03-estoque-com-dicionario.md) (nível 1)
4. [EXERCICIO-04-contador-de-palavras.md](exercicios/EXERCICIO-04-contador-de-palavras.md) (nível 2)

**As duas juntas**

5. [EXERCICIO-05-gastos-por-categoria.md](exercicios/EXERCICIO-05-gastos-por-categoria.md) (desafio)

## Auto-avaliação

- [ ] Sei explicar por que `ponto[0] = 1` falha numa tupla
- [ ] Sei por que `(5)` não é tupla
- [ ] Devolvo dois valores de uma função e desempacoto ao receber
- [ ] Escolho entre `d[chave]` e `d.get(chave)` sabendo o que cada um faz quando a chave não existe
- [ ] Sei contar e somar por categoria
- [ ] Sei dizer quando um dicionário é melhor que uma lista

## Erros comuns

| Erro | O que está acontecendo |
| --- | --- |
| `TypeError: 'tuple' object does not support item assignment` | tupla não muda; se precisa mudar, é lista |
| `AttributeError: 'tuple' object has no attribute 'append'` | o mesmo motivo: converta com `list()` |
| `ValueError: too many values to unpack (expected 2, got 3)` | o número de variáveis não bate com o de valores |
| `KeyError: 'lápis'` | a chave não existe; use `in` ou `.get()` |
| `TypeError: cannot use 'list' as a dict key (unhashable type: 'list')` | chave precisa ser um valor que não muda: texto, número ou tupla |
| `RuntimeError: dictionary changed size during iteration` | você criou ou apagou chave enquanto percorria o dicionário |
| Procurar um valor com `in` e não achar | `in` procura nas chaves; para valores, `valor in d.values()` |

---

Anterior: [Módulo 10 — Matrizes](../modulo-10-matrizes/) | Volte para a trilha: [Módulo 12 — Tratamento de erros](../modulo-12-tratamento-de-erros/)
