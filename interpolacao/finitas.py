import numpy as np
from sympy import symbols, expand

def executar_gregory_newton():
    # Entrada do número de pontos
    try:
        n = int(input("\nNúmero de pontos disponíveis (mínimo 2): "))
        if n < 2:
            print("São necessários pelo menos 2 pontos.")
            return
    except ValueError:
        print("Entrada inválida. Use um número inteiro.")
        return

    X, Y = [], []

    # Entrada dos pontos (x, y)
    print("\n--- Entrada dos Pontos (x, y) ---")
    for i in range(n):
        while True:
            try:
                entrada = input(f"Ponto {i+1} (x y): ").split()
                if len(entrada) != 2:
                    print("Forneça exatamente 2 valores.")
                    continue
                X.append(float(entrada[0]))
                Y.append(float(entrada[1]))
                break
            except ValueError:
                print("Erro: valores inválidos.")

    # Ponto de interpolação
    try:
        x_interp = float(input("\nDigite o ponto x para interpolar: "))
    except ValueError:
        print("Entrada inválida.")
        return

    # Calcula valor interpolado, coeficientes Δ e polinômio
    try:
        y_val, coef, H = gregory_newton_progressiva(X, Y, x_interp)
        polinomio = gerar_polinomio_gregory(X, coef, H)

        print("\n--- Resultado ---")
        print(f"Coeficientes Δ: {coef}")  # diferenças progressivas
        print(f"Polinômio expandido: P(x) = {polinomio}")
        print(f"Valor interpolado em x = {x_interp:.4f}: P(x) = {y_val:.6f}")

    except Exception as e:
        print(f"\nErro: {e}")


# Função auxiliar para cálculo de fatorial
def fatorial(k):
    return 1 if k == 0 else np.prod(range(1, k+1))


def gregory_newton_progressiva(X, Y, x_interp):
    n = len(X)
    H = X[1] - X[0]

    # Verifica se os pontos são equidistantes
    for i in range(2, n):
        if abs((X[i] - X[i-1]) - H) > 1e-9:
            raise ValueError("Os pontos x_i devem ser equidistantes.")

    # Monta tabela de diferenças progressivas
    T = np.zeros((n, n))
    T[:,0] = Y
    for k in range(1, n):
        for i in range(n-k):
            T[i,k] = T[i+1,k-1] - T[i,k-1]

    coef = T[0,:]  # coeficientes Δ

    # Calcula valor interpolado usando fórmula de Gregory-Newton
    x0 = X[0]
    u = (x_interp - x0) / H
    y_interp = coef[0]
    termo = 1.0
    for k in range(1, n):
        termo *= (u - (k-1))
        y_interp += coef[k] / fatorial(k) * termo

    return y_interp, coef, H


# Gera polinômio simbólico expandido
def gerar_polinomio_gregory(X, coef, H):
    x = symbols('x')
    x0 = X[0]
    u = (x - x0)/H

    P = coef[0]
    termo = 1
    for k in range(1, len(coef)):
        termo *= (u - (k-1))
        P += coef[k]/fatorial(k) * termo

    return expand(P)


# Executa o método
executar_gregory_newton()
