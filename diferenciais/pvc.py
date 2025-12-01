import numpy as np
import math

def pvc_diferencas_finitas(P, Q, R, a, b, alpha, beta, n_internos):
    """
    Resolve y'' + P(x)y' + Q(x)y = R(x) com condições de contorno y(a)=alpha, y(b)=beta
    usando o método de diferenças finitas.

    Parâmetros:
    - P, Q, R: funções de x
    - a, b: limites do intervalo
    - alpha, beta: condições de contorno
    - n_internos: número de pontos internos (discretização)
    
    Retorna:
    - X: array de pontos do intervalo [a,b] (incluindo os extremos)
    - Y: array da solução aproximada y(x)
    """
    N = n_internos
    h = (b - a) / (N + 1)              # passo da discretização
    X = np.linspace(a, b, N + 2)       # pontos x: inclui extremos e internos

    A = np.zeros((N, N))               # matriz do sistema
    B = np.zeros(N)                     # vetor RHS

    # Montagem da matriz tridiagonal e vetor B
    for i in range(N):
        x_i = X[i + 1]                 # ponto interno
        Pi = P(x_i)
        Qi = Q(x_i)
        Ri = R(x_i)

        # coeficientes do esquema de diferenças finitas
        L = 1/h**2 - Pi/(2*h)          # subdiagonal
        D = -2/h**2 + Qi                # diagonal principal
        U = 1/h**2 + Pi/(2*h)           # superdiagonal

        A[i, i] = D
        if i > 0:
            A[i, i-1] = L
        if i < N-1:
            A[i, i+1] = U

        B[i] = Ri
        # Ajuste do RHS para as condições de contorno
        if i == 0:
            B[i] -= L * alpha
        if i == N-1:
            B[i] -= U * beta

    # Resolve o sistema tridiagonal
    Y_interno = np.linalg.solve(A, B)
    # Adiciona os valores das condições de contorno
    Y = np.concatenate(([alpha], Y_interno, [beta]))

    return X, Y


def executar_pvc_mod():
    """
    Interface para o usuário definir o PVC e calcular a solução aproximada
    """
    print("Modelo: y'' + P(x)y' + Q(x)y = R(x)")

    # Entrada das funções como strings e conversão para funções lambda
    P_str = input("Digite P(x):")
    Q_str = input("Digite Q(x): ")
    R_str = input("Digite R(x): ")
    
    P = lambda x: eval(P_str, {'x': x, 'math': math, 'np': np})
    Q = lambda x: eval(Q_str, {'x': x, 'math': math, 'np': np})
    R = lambda x: eval(R_str, {'x': x, 'math': math, 'np': np})

    # Limites do intervalo e condições de contorno
    a = float(input("Limite inferior a: "))
    b = float(input("Limite superior b: "))
    alpha = float(input("Condição de contorno y(a) = "))
    beta = float(input("Condição de contorno y(b) = "))
    n_internos = int(input("Número de pontos internos: "))

    # Calcula a solução
    X, Y = pvc_diferencas_finitas(P, Q, R, a, b, alpha, beta, n_internos)

    # Impressão organizada dos resultados
    print("\n--- Solução Numérica ---")
    print(f"{'i':>3} | {'x_i':>10} | {'y_i (aprox.)':>15}")
    print("-"*34)
    for i, (xi, yi) in enumerate(zip(X, Y)):
        print(f"{i:>3} | {xi:>10.6f} | {yi:>15.6f}")


# Executar
executar_pvc_mod()
