
# Apresenta o tabuleiro do jogo.
def mostrar_tabuleiro(tabuleiro):
    print()
    print(" " + tabuleiro[0] + " | " + tabuleiro[1] + " | " + tabuleiro[2])
    print("---+---+---")
    print(" " + tabuleiro[3] + " | " + tabuleiro[4] + " | " + tabuleiro[5])
    print("---+---+---")
    print(" " + tabuleiro[6] + " | " + tabuleiro[7] + " | " + tabuleiro[8])
    print()


# Verifica se existe uma combinação vencedora.
def verificar_vencedor(tabuleiro):
    combinacoes = [
        (0, 1, 2),  # Primeira linha
        (3, 4, 5),  # Segunda linha
        (6, 7, 8),  # Terceira linha
        (0, 3, 6),  # Primeira coluna
        (1, 4, 7),  # Segunda coluna
        (2, 5, 8),  # Terceira coluna
        (0, 4, 8),  # Diagonal principal
        (2, 4, 6)   # Diagonal secundária
    ]

    # Percorre todas as combinações possíveis.
    for combinacao in combinacoes:
        a, b, c = combinacao

        if tabuleiro[a] == tabuleiro[b] == tabuleiro[c]:
            return tabuleiro[a]

    return None

# Identifica os índices das posições livres do tabuleiro.
def posicoes_livres(tabuleiro):
    livres = []

    for i in range(len(tabuleiro)):
        if tabuleiro[i] != "X" and tabuleiro[i] != "O":
            livres.append(i)

    return livres

# Avalia as jogadas possíveis através do algoritmo Minimax.
def minimax(tabuleiro, jogador):

    # Verifica se existe um vencedor.
    vencedor = verificar_vencedor(tabuleiro)

    # Casos base da recursividade.
    if vencedor == "X":
        return 1

    if vencedor == "O":
        return -1

    if len(posicoes_livres(tabuleiro)) == 0:
        return 0

    # O jogador X procura maximizar a pontuação.
    if jogador == "X":
        melhor_pontuacao = -2

        for i in posicoes_livres(tabuleiro):
            valor_anterior = tabuleiro[i]

            # Simula uma jogada do jogador X.
            tabuleiro[i] = "X"

            pontuacao = minimax(tabuleiro, "O")

            # Repõe o tabuleiro original.
            tabuleiro[i] = valor_anterior

            if pontuacao > melhor_pontuacao:
                melhor_pontuacao = pontuacao

        return melhor_pontuacao
    # O jogador O procura minimizar a pontuação.
    else:
        melhor_pontuacao = 2

        for i in posicoes_livres(tabuleiro):
            valor_anterior = tabuleiro[i]

            # Simula uma jogada do jogador O.
            tabuleiro[i] = "O"

            pontuacao = minimax(tabuleiro, "X")

            # Repõe o tabuleiro original.
            tabuleiro[i] = valor_anterior

            if pontuacao < melhor_pontuacao:
                melhor_pontuacao = pontuacao

        return melhor_pontuacao

# Determina a melhor jogada para o computador.
def melhor_jogada(tabuleiro, jogador):

    melhor_posicao = None

    if jogador == "X":
        melhor_pontuacao = -2
        adversario = "O"
    else:
        melhor_pontuacao = 2
        adversario = "X"

    # Experimenta todas as posições disponíveis.
    for i in posicoes_livres(tabuleiro):
        valor_anterior = tabuleiro[i]

        # Simula a jogada do computador.
        tabuleiro[i] = jogador

        pontuacao = minimax(tabuleiro, adversario)

        # Desfaz a jogada simulada.
        tabuleiro[i] = valor_anterior

        # Guarda a melhor jogada encontrada.
        if jogador == "X" and pontuacao > melhor_pontuacao:
            melhor_pontuacao = pontuacao
            melhor_posicao = i

        elif jogador == "O" and pontuacao < melhor_pontuacao:
            melhor_pontuacao = pontuacao
            melhor_posicao = i

    return melhor_posicao

# Permite escolher o modo de jogo.
def escolher_modo():
    print("\n===== JOGO DO GALO =====")
    print("1 - Humano contra humano")
    print("2 - Humano contra computador")
    print("3 - Computador contra computador")

    modo = input("Escolha o modo de jogo (1-3): ")

    # Valida a opção introduzida.
    while modo not in ("1", "2", "3"):
        print("Opção inválida.")
        modo = input("Escolha uma opção válida (1-3): ")

    return modo

def jogar(modo):
    # Cria um tabuleiro com nove posições.
    tabuleiro = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

    # O primeiro jogador começa com X.
    jogador = "X"

    # Continua enquanto existirem jogadas disponíveis.
    while True:
        mostrar_tabuleiro(tabuleiro)

        print("Vez do jogador", jogador)

         # Verifica se é a vez do computador.
        if modo == "3" or (modo == "2" and jogador == "X"):

            posicao = melhor_jogada(tabuleiro, jogador)

            print("O computador escolheu a posição:", posicao + 1)

            tabuleiro[posicao] = jogador

        else:
            # Pede uma posição ao jogador humano.
            posicao = input("Escolha uma posição (1-9): ")

            if not posicao.isdigit():
                print("Entrada inválida. Introduza um número de 1 a 9.")
                continue

            posicao = int(posicao)

            if posicao < 1 or posicao > 9:
                print("Posição inválida. Escolha um número de 1 a 9.")
                continue

            if tabuleiro[posicao - 1] in ("X", "O"):
                print("Essa posição já está ocupada. Escolha outra.")
                continue

            tabuleiro[posicao - 1] = jogador

        # Verifica se o jogador ganhou.
        vencedor = verificar_vencedor(tabuleiro)

        if vencedor is not None:
            mostrar_tabuleiro(tabuleiro)
            print("O jogador", vencedor, "venceu!")
            return vencedor

                # Verifica se o tabuleiro está cheio.
        if len(posicoes_livres(tabuleiro)) == 0:
            mostrar_tabuleiro(tabuleiro)
            print("O jogo terminou empatado!")
            return "Empate"

        # Alterna o jogador.
        if jogador == "X":
            jogador = "O"
        else:
            jogador = "X"


# Inicializa as estatísticas dos dois jogadores.
vitorias_x = 0
derrotas_x = 0
empates_x = 0

vitorias_o = 0
derrotas_o = 0
empates_o = 0

# Permite jogar várias partidas.
continuar = "S"

while continuar == "S":

    # Permite selecionar o modo antes de cada partida.
    modo = escolher_modo()

    resultado = jogar(modo)

    # Atualiza as estatísticas conforme o resultado.
    if resultado == "X":
        vitorias_x = vitorias_x + 1
        derrotas_o = derrotas_o + 1

    elif resultado == "O":
        vitorias_o = vitorias_o + 1
        derrotas_x = derrotas_x + 1

    else:
        empates_x = empates_x + 1
        empates_o = empates_o + 1

    # Pergunta se os jogadores querem jogar novamente.
    continuar = input("Desejam jogar novamente? (S/N): ").upper()

    while continuar != "S" and continuar != "N":
        print("Opção inválida.")
        continuar = input("Introduza S para continuar ou N para terminar: ").upper()


# Apresenta as estatísticas finais.
print("\n===== ESTATÍSTICAS FINAIS =====")

print("\nJogador X:")
print("Vitórias:", vitorias_x)
print("Derrotas:", derrotas_x)
print("Empates:", empates_x)

print("\nJogador O:")
print("Vitórias:", vitorias_o)
print("Derrotas:", derrotas_o)
print("Empates:", empates_o)