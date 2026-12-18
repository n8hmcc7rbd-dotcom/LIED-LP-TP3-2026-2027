# Exercício 3 — Gestão de Reservas de Cinema

## Descrição

Este exercício consiste na evolução do programa de reserva de
lugares desenvolvido no segundo trabalho prático.

O programa permite gerir cinco salas de cinema de um centro
comercial, com diferentes dimensões, preços de bilhete e três
sessões diárias por sala.

## Características das salas

| Sala | Filas | Lugares por fila | Lotação | Preço |
|------|-------|------------------|---------|-------|
| 1 | 8 | 8 | 64 | 5,50 € |
| 2 | 10 | 10 | 100 | 6,00 € |
| 3 | 12 | 10 | 120 | 6,50 € |
| 4 | 15 | 12 | 180 | 7,00 € |
| 5 | 18 | 14 | 252 | 7,50 € |

As dimensões e os preços podem ser alterados no dicionário
de configurações presente no módulo cinema.py.

## Horários

Cada sala dispõe de três sessões diárias independentes.

- 15h00
- 18h00
- 21h00

## Funcionalidades

- Consulta das salas, lotações, preços e horários.
- Visualização dos lugares livres e ocupados.
- Reserva de lugares por sala e sessão.
- Validação dos dados introduzidos.
- Prevenção de reservas duplicadas.
- Consulta das estatísticas de cada sessão.
- Consulta das estatísticas acumuladas por sala.
- Consulta das estatísticas globais do centro comercial.

## Organização dos módulos

- `cinema.py` — criação das salas, gestão das sessões,
  apresentação da ocupação e reserva de lugares.
- `estatisticas.py` — cálculo da ocupação, dos lugares
  disponíveis e das receitas.
- `main.py` — menu principal e interação com o utilizador.

## Estruturas de dados utilizadas

- Listas de listas para representar os lugares de cada sessão.
- Dicionários para organizar as salas e os respetivos horários.
- Tuplos para guardar as configurações das salas e devolver
  os resultados estatísticos.

## Execução

Na pasta do exercício, executar o seguinte comando:

    python main.py

Os três ficheiros Python devem estar na mesma pasta.

## Observações

Os lugares livres são representados pela letra L e os lugares
ocupados pela letra X.

As reservas são mantidas em memória durante a execução do
programa. Ao reiniciar o programa, todas as sessões voltam
a apresentar os lugares livres.

## Resultados

Os testes realizados e a análise dos resultados experimentais
encontram-se documentados no relatório do trabalho prático.