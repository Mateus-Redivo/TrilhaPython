# Curiosidades do terminal e da linguagem

Nada aqui é obrigatório nem cai em avaliação. São truques pequenos que deixam os programas mais
divertidos, para depois que o básico estiver funcionando.

| Arquivo | O que faz |
| --- | --- |
| [01_cores.py](01_cores.py) | texto colorido e em negrito |
| [02_limpar_tela.py](02_limpar_tela.py) | limpar o terminal |
| [03_animacoes.py](03_animacoes.py) | texto "digitado" e barra de progresso |
| [04_segredos_da_linguagem.py](04_segredos_da_linguagem.py) | números grandes legíveis, repetir texto, `import this` |

```bash
cd curiosidades
python 01_cores.py
```

## Cores

O terminal entende **códigos ANSI**: uma sequência que começa com `\033[` e muda o jeito de escrever
o que vem depois.

```python
print("\033[32mVerde\033[0m e normal de novo")
```

| Código | Efeito | Código | Efeito |
| --- | --- | --- | --- |
| `\033[0m` | volta ao normal | `\033[31m` | vermelho |
| `\033[1m` | negrito | `\033[32m` | verde |
| `\033[4m` | sublinhado | `\033[33m` | amarelo |
| `\033[44m` | fundo azul | `\033[36m` | ciano |

Termine sempre com `\033[0m`, senão o resto do terminal continua colorido.

Funciona no terminal do VS Code, no Windows Terminal e nos terminais do Linux e do macOS. Numa
janela antiga do `cmd` podem aparecer os códigos no lugar das cores.

## Limpar a tela

```python
import os

if os.name == "nt":             # Windows
    os.system("cls")
else:                           # Linux e macOS
    os.system("clear")
```

`os.system` executa um comando do computador. **Nunca** monte esse comando com algo que o usuário
digitou.

## Mais ideias

Os jogos [Blackjack](../projetos/jogos/05_Blackjack.py) e [Termoo](../projetos/jogos/06_Termoo.py)
limpam a tela desse jeito. Que tal colorir o Termoo, ou a sua versão da forca?
