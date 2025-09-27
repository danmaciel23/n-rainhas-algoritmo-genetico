# Algoritmo Genético para o Problema das 8 Damas


Este projeto implementa um algoritmo genético em Python para resolver o problema das 8 damas, onde o objetivo é posicionar 8 damas em um tabuleiro 8x8 sem que elas se ataquem.


## Como funciona
- Cada indivíduo é representado por uma lista de tamanho 8, indicando a linha de cada dama em cada coluna.
- A função de aptidão conta o número de conflitos (mesma linha ou diagonal).
- O algoritmo utiliza:
- **Seleção por torneio** para escolher pais mais aptos.
- **Crossover de um ponto** para gerar filhos.
- **Mutação** para alterar a linha de uma dama aleatoriamente.
- O processo se repete até encontrar uma solução sem conflitos.


## Como executar
1. Certifique-se de ter Python 3 instalado.
2. Salve o código em `genetic_8queens.py`.
3. Execute:
```
python genetic_8queens.py
```
4. O programa exibirá a melhor solução encontrada e seu fitness.


## Estrutura do Código
- `create_individual()` - cria uma configuração aleatória de damas.
- `fitness(ind)` - calcula quantos conflitos existem.
- `tournament_selection(pop, k)` - escolhe o melhor entre k indivíduos.
- `crossover(p1, p2)` - gera filhos a partir de dois pais.
- `mutate(ind)` - altera aleatoriamente a posição de uma dama.
- `genetic_algorithm()` - controla o processo evolutivo.


## Observações
- Não garante encontrar solução perfeita em todas as execuções, mas a probabilidade aumenta com tamanho da população e número de gerações.
'''
