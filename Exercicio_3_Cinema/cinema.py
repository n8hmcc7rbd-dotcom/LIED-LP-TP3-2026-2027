# Cria uma sala com todos os lugares livres.
def criar_sala(num_filas, num_lugares):
    sala = []

    for fila in range(num_filas):
        lugares = ["L"] * num_lugares
        sala.append(lugares)

    return sala

# Cria as três sessões diárias de uma sala.
def criar_sessoes(num_filas, num_lugares):

    horarios = ("15h00", "18h00", "21h00")
    sessoes = {}

    for horario in horarios:
        sessoes[horario] = criar_sala(num_filas, num_lugares)

    return sessoes

# Cria as cinco salas do centro comercial.
def criar_cinema():

    # Configuração de cada sala: filas, lugares por fila e preço.
    configuracoes = {
        1: (8, 8, 5.50),
        2: (10, 10, 6.00),
        3: (12, 10, 6.50),
        4: (15, 12, 7.00),
        5: (18, 14, 7.50)
    }

    salas = {}

    for numero in configuracoes:
        filas, lugares, preco = configuracoes[numero]

        salas[numero] = {
            "filas": filas,
            "lugares": lugares,
            "preco": preco,
            "sessoes": criar_sessoes(filas, lugares)
        }

    return salas
# Apresenta os lugares livres e ocupados de uma sessão.
def mostrar_ocupacao(sala):

    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    print("\n========== OCUPAÇÃO DA SALA ==========")
    print("L = Livre | X = Ocupado\n")

    # Apresenta as letras das colunas.
    print("     ", end="")

    for i in range(len(sala[0])):
        print(letras[i], end="   ")

    print()

    # Apresenta o número de cada fila e os respetivos lugares.
    for i in range(len(sala)):
        print(f"{i + 1:2d}   ", end="")

        for lugar in sala[i]:
            print(lugar, end="   ")

        print()

# Efetua a reserva de um lugar numa sessão.
def reservar_lugar(sessao, fila, coluna):

    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Verifica se a fila existe.
    if fila < 1 or fila > len(sessao):
        print("Fila inválida.")
        return False

    # Verifica se a coluna existe.
    if len(coluna) != 1 or coluna not in letras[:len(sessao[0])]:
        print("Coluna inválida.")
        return False

    # Converte a fila e a coluna nos respetivos índices.
    indice_fila = fila - 1
    indice_coluna = letras.index(coluna)

    # Verifica se o lugar já está ocupado.
    if sessao[indice_fila][indice_coluna] == "X":
        print("Este lugar já está ocupado.")
        return False

    # Regista a reserva.
    sessao[indice_fila][indice_coluna] = "X"

    print("Reserva efetuada com sucesso.")
    return True