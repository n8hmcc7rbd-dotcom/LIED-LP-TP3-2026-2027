# Exercício 2 — Jogo do Galo 2.0

## Descrição

Este exercício consiste na evolução do Jogo do Galo desenvolvido
no segundo trabalho prático, acrescentando a possibilidade de
jogar contra o computador e de assistir a uma partida entre dois
jogadores controlados pelo computador.

## Modos de jogo

1. Humano contra humano.
2. Humano contra computador (humano O e computador X).
3. Computador contra computador.

## Estratégia do computador

Foi utilizado o algoritmo Minimax, que permite avaliar as jogadas
possíveis através da simulação recursiva das partidas.

A cada resultado é atribuída uma pontuação:

- Vitória de X: 1.
- Empate: 0.
- Vitória de O: -1.

O jogador X procura maximizar a pontuação, enquanto o jogador O
procura minimizá-la.

## Funções implementadas

- `mostrar_tabuleiro()` — apresenta o estado atual do tabuleiro.
- `verificar_vencedor()` — verifica as combinações vencedoras.
- `posicoes_livres()` — identifica as posições disponíveis.
- `minimax()` — avalia os resultados possíveis das jogadas.
- `melhor_jogada()` — determina a melhor jogada do computador.
- `escolher_modo()` — permite selecionar o modo de jogo.
- `jogar()` — controla o decorrer de uma partida.

## Execução

Na pasta do exercício, executar o seguinte comando:

    python jogo_galo.py

## Funcionalidades adicionais

- Validação das posições introduzidas.
- Deteção de posições ocupadas.
- Identificação de vitórias e empates.
- Possibilidade de realizar várias partidas consecutivas.
- Apresentação das estatísticas acumuladas.

## Resultados

Os testes realizados e a análise dos resultados experimentais
encontram-se documentados no relatório do trabalho prático.
