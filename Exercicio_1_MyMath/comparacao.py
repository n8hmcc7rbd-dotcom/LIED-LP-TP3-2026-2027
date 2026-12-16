import math
import MyMath

def testar_seno():
    """Compara a série de Taylor do seno com math.sin()."""
    valores_x = [1, 5]
    valores_n = [3, 5, 10, 15]

    for x in valores_x:
        print(f"\nSENO — x = {x} radianos")
        print("N | MyMath | math.sin | Erro absoluto")
        print("-" * 60)

        for n in valores_n:
            resultado_mymath = MyMath.seno(x, n)
            resultado_math = math.sin(x)

            erro = abs(resultado_mymath - resultado_math)

            print(
                f"{n:2d} | "
                f"{resultado_mymath:.10f} | "
                f"{resultado_math:.10f} | "
                f"{erro:.3e}"
            )


def testar_raiz_quadrada():
    """Compara o método de Heron com math.sqrt()."""

    numeros = [2, 10, 16, 25, 100]

    print("\nRAIZ QUADRADA — Método de Heron")
    print("Número | MyMath | math.sqrt | Erro absoluto")
    print("-" * 65)

    for numero in numeros:
        resultado_mymath = MyMath.raiz_quadrada(numero)
        resultado_math = math.sqrt(numero)

        erro = abs(resultado_mymath - resultado_math)

        print(
            f"{numero:6d} | "
            f"{resultado_mymath:.15f} | "
            f"{resultado_math:.15f} | "
            f"{erro:.3e}"
        )

def testar_cosseno():
    """Compara a série de Taylor do cosseno com math.cos()."""

    valores_x = [1, 5]
    valores_n = [3, 5, 10, 15]

    for x in valores_x:
        print(f"\nCOSSENO — x = {x} radianos")
        print("N | MyMath | math.cos | Erro absoluto")
        print("-" * 60)

        for n in valores_n:
            resultado_mymath = MyMath.cosseno(x, n)
            resultado_math = math.cos(x)

            erro = abs(resultado_mymath - resultado_math)

            print(
                f"{n:2d} | "
                f"{resultado_mymath:.10f} | "
                f"{resultado_math:.10f} | "
                f"{erro:.3e}"
            )

def testar_tangente():
    """Compara a tangente calculada pela MyMath com math.tan()."""

    valores_x = [1, 5]
    valores_n = [3, 5, 10, 15]

    for x in valores_x:
        print(f"\nTANGENTE — x = {x} radianos")
        print("N | MyMath | math.tan | Erro absoluto")
        print("-" * 60)

        for n in valores_n:
            resultado_mymath = MyMath.tangente(x, n)
            resultado_math = math.tan(x)

            erro = abs(resultado_mymath - resultado_math)

            print(
                f"{n:2d} | "
                f"{resultado_mymath:.10f} | "
                f"{resultado_math:.10f} | "
                f"{erro:.3e}"
            )

def testar_cotangente():
    """Compara a cotangente da MyMath com a biblioteca math."""

    valores_x = [1, 5]
    valores_n = [3, 5, 10, 15]
    for x in valores_x:
        print(f"\nCOTANGENTE — x = {x} radianos")
        print("N | MyMath | math | Erro absoluto")
        print("-" * 60)

        for n in valores_n:
            resultado_mymath = MyMath.cotangente(x, n)
            resultado_math = math.cos(x) / math.sin(x)

            erro = abs(resultado_mymath - resultado_math)

            print(
                f"{n:2d} | "
                f"{resultado_mymath:.10f} | "
                f"{resultado_math:.10f} | "
                f"{erro:.3e}"
            )

def testar_exponencial():
    """Compara a exponencial da MyMath com math.exp()."""

    valores_x = [1, 5, -1]
    valores_n = [3, 5, 10, 15, 25]

    for x in valores_x:
         print(f"\nEXPONENCIAL — x = {x}")
         print("N | MyMath | math.exp | Erro absoluto")
         print("-" * 60)

         for n in valores_n:
            resultado_mymath = MyMath.exponencial(x, n)
            resultado_math = math.exp(x)

            erro = abs(resultado_mymath - resultado_math)

            print(
                f"{n:2d} | "
                f"{resultado_mymath:.10f} | "
                f"{resultado_math:.10f} | "
                f"{erro:.3e}"
            )



testar_seno()
testar_raiz_quadrada()
testar_cosseno()
testar_tangente()
testar_cotangente()
testar_exponencial()