import numpy as np
from sympy import symbols, expand

def executar_newton_dd_mod():
    # Entrada do número de pontos
    try:
        n_pontos = int(input("\nNúmero de pontos disponíveis (mínimo 2): "))
        if n_pontos < 2:
            print("São necessários pelo menos 2 pontos para interpolação.")
            return
    except ValueError:
        print("Entrada inválida. Use um número inteiro.")
        return

    X, Y = [], []

    # Entrada dos pontos (x, y)
    print("\n--- Entrada dos pontos (x, y) ---")
    for i in range(n_pontos):
        while True:
            try:
                dados = input(f"Ponto {i+1} (x y): ").split()
                if len(dados) != 2:
                    print("Forneça exatamente 2 valores.")
                    continue
                X.append(float(dados[0]))
                Y.append(float(dados[1]))
                break
            except ValueError:
                print("Valores inválidos. Tente novamente.")

    # Ponto de interpolação
    try:
        x_interp = float(input("\nDigite o ponto x para interpolar: "))
    except ValueError:
        print("Entrada inválida.")
        return

    # Calcula valor interpolado e polinômio
    try:
        y_interp, coef = newton_dif_div(X, Y, x_interp)
        polinomio = polinomio_newton_expandido(X, coef)

        print("\n--- Resultado ---")
        print(f"Coeficientes (diferenças divididas): {coef}")
        print(f"Polinômio expandido: P(x) = {polinomio}")
        print(f"Valor interpolado em x = {x_interp:.4f}: P(x) = {y_interp:.6f}")

    except Exception as e:
        print(f"Erro: {e}")


def newton_dif_div(X, Y, x_val):
    n = len(X)
    tabela = np.zeros((n, n))
    tabela[:, 0] = Y  # primeira coluna = valores Y

    # Preenche a tabela de diferenças divididas
    for j in range(1, n):
        for i in range(n - j):
            if X[i + j] - X[i] == 0:
                raise ValueError("Os pontos x_i devem ser distintos.")
            tabela[i, j] = (tabela[i + 1, j - 1] - tabela[i, j - 1]) / (X[i + j] - X[i])

    coeficientes = tabela[0, :]  # coeficientes do polinômio de Newton

    # Calcula valor interpolado em x_val
    y_interp = coeficientes[0]
    termo = 1
    for k in range(1, n):
        termo *= (x_val - X[k - 1])
        y_interp += coeficientes[k] * termo

    return y_interp, coeficientes


def polinomio_newton_expandido(X, coef):
    x = symbols('x')
    n = len(coef)
    P = 0
    termo = 1
    for k in range(n):
        P += coef[k] * termo  # adiciona cada termo do polinômio
        if k < n-1:
            termo *= (x - X[k])  # constrói produto (x - x0)(x - x1)...
    return expand(P)  # expande para formato polinomial "bonito"

# Executa o método
executar_newton_dd_mod()
