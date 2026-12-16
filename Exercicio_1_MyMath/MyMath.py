def raiz_quadrada(numero, tolerancia=1e-12, max_iteracoes=200):
    """
    Calcula a raiz quadrada de um número não negativo
    através do método iterativo de Heron.
    """

    if numero < 0:
        raise ValueError("O número não pode ser negativo.")

    if numero == 0:
        return 0.0

    aproximacao = float(numero) if numero >= 1 else 1.0

    for i in range(max_iteracoes):
        nova_aproximacao = (aproximacao + numero / aproximacao) / 2

        if abs(nova_aproximacao - aproximacao) <= tolerancia * abs(nova_aproximacao):
            return nova_aproximacao

        aproximacao = nova_aproximacao

    raise ArithmeticError("O algoritmo não convergiu no limite de iterações.")


def seno(x, n_termos=15):
    """
    Aproxima o seno de x, em radianos, utilizando
    N termos da série de Taylor.
    """
    if n_termos < 1:
        raise ValueError("O número de termos deve ser positivo.")

    x = float(x)
    termo = x
    resultado = 0.0

    for k in range(n_termos):
        resultado += termo
        termo = -termo * x**2 / ((2*k + 2) * (2*k + 3))

    return resultado


def cosseno(x, n_termos=15):
    """Calcula o cosseno através da série de Taylor."""

    if n_termos < 1:
        raise ValueError("O número de termos deve ser positivo.")

    x = float(x)
    termo = 1.0
    resultado = 0.0

    for k in range(n_termos):
        resultado += termo
        termo = -termo * x**2 / ((2*k + 1) * (2*k + 2))

    return resultado


def tangente(x, n_termos=15):
    """Aproxima a tangente a partir das séries de Taylor do seno e cosseno."""

    resultado_seno = seno(x, n_termos)
    resultado_cosseno = cosseno(x, n_termos)

    if abs(resultado_cosseno) < 1e-12:
        raise ValueError("Tangente indefinida ou numericamente instável.")

    return resultado_seno / resultado_cosseno


def cotangente(x, n_termos=15):
    """Aproxima a cotangente utilizando as séries do seno e do cosseno."""

    resultado_seno = seno(x, n_termos)
    resultado_cosseno = cosseno(x, n_termos)

    if abs(resultado_seno) < 1e-12:
        raise ValueError("Cotangente indefinida ou numericamente instável.")

    return resultado_cosseno / resultado_seno


def exponencial(x, n_termos=15):
    """Calcula a exponencial através da série de Taylor."""

    if not isinstance(n_termos, int) or n_termos < 1:
        raise ValueError("O número de termos deve ser um inteiro positivo.")

    x = float(x)
    termo = 1.0
    resultado = 0.0

    for k in range(n_termos):
        resultado += termo
        termo = termo * x / (k + 1)

    return resultado

