import MyMath

# Pedir os valores ao utilizador
numero = float(input("Número para calcular a raiz quadrada: "))
x = float(input("Valor de x (em radianos): "))
n = int(input("Número de termos da série de Taylor: "))

# Apresentar os resultados
print("\nRESULTADOS DA BIBLIOTECA MYMATH")
print("-" * 40)

print("Raiz quadrada:", MyMath.raiz_quadrada(numero))
print("Seno:", MyMath.seno(x, n))
print("Cosseno:", MyMath.cosseno(x, n))
print("Tangente:", MyMath.tangente(x, n))
print("Cotangente:", MyMath.cotangente(x, n))
print("Exponencial:", MyMath.exponencial(x, n))



