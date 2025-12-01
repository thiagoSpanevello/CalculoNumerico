import numpy as np
from sympy import symbols, expand

def executar_lagrange():
    # Número de pontos para interpolação
    try:
        n = int(input("\nNúmero de pontos disponíveis (mínimo 2): "))
        if n < 2:
            print("São necessários pelo menos 2 pontos para interpolação.")
            return
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
        return

    X, Y = [], []

    # Entrada dos pontos (x, y)
    print("\n--- Entrada dos Pontos (x, y) ---")
    for i in range(n):
        while True:
            try:
                entrada = input(f"Ponto {i+1} (x y): ").split()
                if len(entrada) != 2:
                    print("Forneça exatamente 2 valores (x e y).")
                    continue
                X.append(float(entrada[0]))
                Y.append(float(entrada[1]))
                break
            except ValueError:
                print("Valores inválidos. Tente novamente.")

    # Ponto de interpolação
    try:
        x_interp = float(input("\nDigite o ponto x para interpolar: "))
    except ValueError:
        print("Entrada inválida.")
        return

    # Calcula valor interpolado e polinômio simbólico
    try:
        y_val = lagrange_interpolacao(X, Y, x_interp)
        polinomio = gerar_polinomio_lagrange(X, Y)

        print("\n--- Resultado ---")
        print(f"Polinômio expandido: P(x) = {polinomio}")
        print(f"Valor interpolado em x = {x_interp:.4f}: P(x) = {y_val:.6f}")

    except Exception as e:
        print(f"\nErro: {e}")


# Calcula o valor interpolado no ponto x_val usando fórmula de Lagrange
def lagrange_interpolacao(X, Y, x_val):
    n = len(X)
    y = 0.0

    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                if X[i] == X[j]:
                    raise ValueError(f"Pontos x_i devem ser distintos. X[{i}] = X[{j}]")
                # L_i é o polinômio base de Lagrange L_i(x)
                L_i *= (x_val - X[j]) / (X[i] - X[j])
        # Soma ponderada pelo valor Y[i]
        y += Y[i] * L_i

    return y


# Gera o polinômio simbólico expandido P(x)
def gerar_polinomio_lagrange(X, Y):
    x = symbols('x')
    n = len(X)
    P = 0

    for i in range(n):
        L_i = 1
        for j in range(n):
            if i != j:
                L_i *= (x - X[j]) / (X[i] - X[j])
        P += Y[i] * L_i  # soma ponderada para formar P(x)

    return expand(P)


# Executa o método
executar_lagrange()
