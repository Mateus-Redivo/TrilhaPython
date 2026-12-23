# Exercício 03 — Minha biblioteca (desafio)

| Nível | Tempo estimado | Conceitos |
| --- | --- | --- |
| 3 de 3 | 60 min | módulo próprio, `import`, `__name__` |

## Objetivo

Dividir um programa em dois arquivos: um só com **regras**, outro só com a **conversa** com o
usuário.

## Requisitos

1. Crie `validacoes.py` com as funções abaixo. Nenhuma usa `input`.

| Função | Recebe | Devolve |
| --- | --- | --- |
| `nota_e_valida` | um número | `True` se estiver entre 0 e 10 |
| `nome_e_valido` | um texto | `True` se sobrar algo depois do `strip()` |
| `calcular_media` | uma lista de notas | a média, ou `0` se a lista estiver vazia |

2. Crie `cadastro.py`, na mesma pasta, que importa `validacoes`, pede o nome e três notas
   (repetindo o pedido enquanto o valor for inválido) e mostra a média.
3. Em `validacoes.py`, coloque testes das três funções dentro de `if __name__ == "__main__":`.

## Exemplo de saída

```text
Nome: Ana
Nota 1: 11
Nota inválida.
Nota 1: 8
Nota 2: 7
Nota 3: 9
Ana: média 8.00
```

## Critérios de aceitação

- [ ] `python validacoes.py` mostra os testes
- [ ] `python cadastro.py` **não** mostra os testes
- [ ] `validacoes.py` não tem nenhum `input`
- [ ] Os limites 0 e 10 estão em constantes

## Desafio opcional

Faça o `cadastro.py` não quebrar quando digitarem `abc` numa nota. O
[módulo 12](../../modulo-12-tratamento-de-erros/) ensina como.

---

Gabarito: [gabaritos/modulo-09/ex03-minha-biblioteca/](../../gabaritos/modulo-09/ex03-minha-biblioteca/), depois de tentar, não antes.
