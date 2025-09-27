import random
# -------------------DANILO MACIEL & SAMARA COELHO--------------
# Algoritmo Genético para o Problema das N-Damas

N = 8  # Rainhas
TAM_POP = 100  # população
MAX_GER = 1000  # número máximo de gerações
TAXA_MUT = 0.2  # taxa de mutação



# Cria individuo aleatório
def criar_individuo():
    return [random.randint(0, N - 1) for _ in range(N)]

# Função de aptidão (quanto menor o número de conflitos, melhor)
def fitness(ind):
    conflitos = 0
    for i in range(N):
        for j in range(i + 1, N):
            if ind[i] == ind[j] or abs(ind[i] - ind[j]) == abs(i - j):
                conflitos += 1
    return -conflitos  

# Seleção por torneio
def selecao_torneio(pop, k=3):
    selecionados = random.sample(pop, k)
    return max(selecionados, key=lambda ind:fitness(ind))

# Crossover de um ponto
def cruzamento(p1, p2):
    ponto = random.randint(1, N - 1)
    filho1 = p1[:ponto] + p2[ponto:]
    filho2 = p2[:ponto] + p1[ponto:]
    return filho1, filho2

# Mutação: altera a linha de uma coluna aleatória
def mutacao(ind):
    if random.random() < TAXA_MUT:
        col = random.randint(0, N - 1)
        ind[col] = random.randint(0, N - 1)
    return ind

# Função para exibir o tabuleiro
def exibir_tabuleiro(solucao):
    for linha in range(N):
        linha_str = ""
        for coluna in range(N):
            if solucao[coluna] == linha:
                linha_str += " R "
            else:
                linha_str += " . "
        print(linha_str)
    print()  # linha extra para separar

# Algoritmo genético
def algoritmo_genetico():
    populacao = [criar_individuo() for _ in range(TAM_POP)]

    for ger in range(MAX_GER):
        populacao = sorted(populacao, key=lambda ind:fitness(ind), reverse=True)
        melhor = populacao[0]

        # Se encontrou solução perfeita (sem conflitos)
        if fitness(melhor) == 0:
            print(f"Solução encontrada na geração {ger}: {melhor}")
            return melhor

        # Nova população
        nova_pop = []
        while len(nova_pop) < TAM_POP:
            p1 = selecao_torneio(populacao)
            p2 = selecao_torneio(populacao)
            f1, f2 = cruzamento(p1, p2)
            nova_pop.append(mutacao(f1))
            nova_pop.append(mutacao(f2))
        populacao = nova_pop

    print("Nenhuma solução perfeita encontrada.")
    return melhor

if __name__ == "__main__":
    
    solucao = algoritmo_genetico()
    print("Melhor solução:", solucao)
    print("Aptidão:",fitness(solucao))
    print("\nTabuleiro obtido:")
    exibir_tabuleiro(solucao)