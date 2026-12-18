import cinema
import estatisticas


# Apresenta o menu principal.
def mostrar_menu():

    print("\n========== GESTÃO DE CINEMA ==========")
    print("1 - Consultar salas e preços")
    print("2 - Consultar ocupação de uma sessão")
    print("3 - Reservar um lugar")
    print("4 - Consultar estatísticas de uma sessão")
    print("5 - Consultar estatísticas de uma sala")
    print("6 - Consultar estatísticas do centro comercial")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    return opcao

# Apresenta as características das cinco salas.
def consultar_salas(salas):

    print("\n========== SALAS DE CINEMA ==========")

    for numero in salas:

        sala = salas[numero]

        lotacao = sala["filas"] * sala["lugares"]

        print("\nSala", numero)
        print("Número de filas:", sala["filas"])
        print("Lugares por fila:", sala["lugares"])
        print("Lotação:", lotacao)
        print(f"Preço do bilhete: {sala['preco']:.2f} €")

        print("Horários:", ", ".join(sala["sessoes"]))

# Permite selecionar uma sala existente.
def selecionar_sala(salas):

    while True:
        numero = input("Introduza o número da sala (1-5): ")

        if numero not in ("1", "2", "3", "4", "5"):
            print("Sala inválida. Tente novamente.")
            continue

        numero = int(numero)

        return numero

# Permite selecionar uma das três sessões.
def selecionar_sessao(sala):

    print("\nHorários disponíveis:")

    for horario in sala["sessoes"]:
        print(horario)

    while True:
        horario = input("Introduza o horário (ex: 15h00): ")

        if horario in sala["sessoes"]:
            return horario

        print("Horário inválido. Tente novamente.")

# Permite selecionar uma sala existente.
def selecionar_sala(salas):

    while True:
        numero = input("Introduza o número da sala (1-5): ")

        if numero not in ("1", "2", "3", "4", "5"):
            print("Sala inválida. Tente novamente.")
            continue

        numero = int(numero)

        return numero

# Permite selecionar uma das três sessões.
def selecionar_sessao(sala):

    print("\nHorários disponíveis:")

    for horario in sala["sessoes"]:
        print(horario)

    while True:
        horario = input("Introduza o horário (ex: 15h00): ")

        if horario in sala["sessoes"]:
            return horario

        print("Horário inválido. Tente novamente.")

 # Apresenta os resultados estatísticos.
def mostrar_estatisticas(resultados):

    ocupados, livres, percentagem, receita = resultados

    print("Lugares ocupados:", ocupados)
    print("Lugares livres:", livres)
    print(f"Taxa de ocupação: {percentagem:.2f}%")
    print(f"Receita total: {receita:.2f} €")

# Inicializa as cinco salas do cinema.
salas = cinema.criar_cinema()

# Mantém o programa em execução até o utilizador sair.
while True:

    opcao = mostrar_menu()

    if opcao == "1":
        consultar_salas(salas)
   
    elif opcao == "2":

        # Seleciona a sala e a sessão.
        numero = selecionar_sala(salas)
        sala = salas[numero]

        horario = selecionar_sessao(sala)
        sessao = sala["sessoes"][horario]

        # Apresenta a ocupação da sessão escolhida.
        print(f"\nSala {numero} - Sessão das {horario}")
        cinema.mostrar_ocupacao(sessao)
    
    elif opcao == "3":

        # Seleciona a sala e a sessão.
        numero = selecionar_sala(salas)
        sala = salas[numero]

        horario = selecionar_sessao(sala)
        sessao = sala["sessoes"][horario]

        # Apresenta os lugares disponíveis.
        print(f"\nSala {numero} - Sessão das {horario}")
        cinema.mostrar_ocupacao(sessao)

        # Solicita os dados da reserva.
        fila = input("Introduza o número da fila: ")

        if not fila.isdecimal():
            print("Fila inválida.")
            continue

        fila = int(fila)

        coluna = input("Introduza a letra do lugar: ").upper()

        # Efetua a reserva e apresenta o preço.
        if cinema.reservar_lugar(sessao, fila, coluna):
            print(f"Preço do bilhete: {sala['preco']:.2f} €")
   
    elif opcao == "0":
        print("Programa terminado.")
        break

    elif opcao == "4":

        # Consulta as estatísticas de uma sessão.
        numero = selecionar_sala(salas)
        sala = salas[numero]

        horario = selecionar_sessao(sala)
        sessao = sala["sessoes"][horario]

        resultados = estatisticas.estatisticas_sessao(
            sessao, sala["preco"]
        )

        print(f"\n===== SALA {numero} - {horario} =====")
        mostrar_estatisticas(resultados)

    elif opcao == "5":

        # Consulta as estatísticas diárias de uma sala.
        numero = selecionar_sala(salas)
        sala = salas[numero]

        resultados = estatisticas.estatisticas_sala(sala)

        print(f"\n===== ESTATÍSTICAS DA SALA {numero} =====")
        mostrar_estatisticas(resultados)

    elif opcao == "6":

        # Consulta as estatísticas de todo o centro comercial.
        resultados = estatisticas.estatisticas_cinema(salas)

        print("\n===== ESTATÍSTICAS DO CENTRO COMERCIAL =====")
        mostrar_estatisticas(resultados)

    else:
        print("Opção inválida. Tente novamente.")