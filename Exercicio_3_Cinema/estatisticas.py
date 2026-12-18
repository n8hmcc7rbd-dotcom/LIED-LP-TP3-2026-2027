# Conta os lugares ocupados numa sessão.
def contar_ocupados(sessao):
    ocupados = 0

    for fila in sessao:
        for lugar in fila:
            if lugar == "X":
                ocupados = ocupados + 1

    return ocupados

# Calcula as estatísticas de uma sessão.
def estatisticas_sessao(sessao, preco):

    lotacao = len(sessao) * len(sessao[0])
    ocupados = contar_ocupados(sessao)
    livres = lotacao - ocupados

    percentagem = (ocupados / lotacao) * 100
    receita = ocupados * preco

    return ocupados, livres, percentagem, receita

# Calcula as estatísticas acumuladas das três sessões de uma sala.
def estatisticas_sala(sala):

    total_ocupados = 0
    total_livres = 0
    total_receita = 0.0

    # Percorre todas as sessões da sala.
    for horario in sala["sessoes"]:

        sessao = sala["sessoes"][horario]

        ocupados, livres, percentagem, receita = estatisticas_sessao(
            sessao, sala["preco"]
        )

        # Acumula os resultados de cada sessão.
        total_ocupados += ocupados
        total_livres += livres
        total_receita += receita

    # Calcula a taxa de ocupação diária.
    lotacao_diaria = total_ocupados + total_livres

    taxa_ocupacao = (total_ocupados / lotacao_diaria) * 100

    return total_ocupados, total_livres, taxa_ocupacao, total_receita

# Calcula as estatísticas globais do centro comercial.
def estatisticas_cinema(salas):

    total_ocupados = 0
    total_livres = 0
    total_receita = 0.0

    # Percorre todas as salas do cinema.
    for numero in salas:

        sala = salas[numero]

        ocupados, livres, percentagem, receita = estatisticas_sala(sala)

        # Acumula os resultados de cada sala.
        total_ocupados += ocupados
        total_livres += livres
        total_receita += receita

    # Calcula a taxa de ocupação global.
    lotacao_total = total_ocupados + total_livres

    taxa_ocupacao = (total_ocupados / lotacao_total) * 100

    return total_ocupados, total_livres, taxa_ocupacao, total_receita