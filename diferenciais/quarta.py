import math
import numpy as np

def executar_rk4_pvi_mod():
    """
    Interface para resolver um PVI dy/dx = f(x, y) usando RK4.
    """
    print("\nResolvendo PVI dy/dx = f(x, y) pelo Método Runge-Kutta 4ª ordem")
    
    # Entrada da função pelo usuário
    f_str = input("Digite f(x, y) = ")
    f = lambda x, y: eval(f_str, {'x': x, 'y': y, 'math': math, 'np': np})

    try:
        # Condições iniciais e parâmetros
        x0 = float(input("Condição inicial x0: "))
        y0 = float(input("Condição inicial y0: "))
        x_fim = float(input("Valor final x_fim: "))
        n = int(input("Número de passos n: "))
        if n <= 0:
            print("O número de passos deve ser positivo.")
            return
    except ValueError:
        print("Entrada inválida. Use apenas números.")
        return

    # Chama a função RK4
    X, Y = rk4(f, x0, y0, x_fim, n)
    h = (x_fim - x0) / n

    # Exibe os resultados
    print("\n--- Resultado ---")
    print(f"Tamanho do passo h = {h:.6f}")
    print("\ni |    x_i    |    y_i (aprox.)")
    print("---|-----------|------------------")
    for i, (xi, yi) in enumerate(zip(X, Y)):
        print(f"{i:2} | {xi:10.6f} | {yi:15.6f}")
    print(f"\nValor aproximado y({x_fim:.6f}) = {Y[-1]:.6f}")


def rk4(f, x0, y0, x_fim, n):
    """
    Implementa o Método de Runge-Kutta de 4ª ordem (RK4) para PVI.

    Parâmetros:
    - f: função f(x, y)
    - x0, y0: condição inicial
    - x_fim: ponto final do intervalo
    - n: número de passos

    Retorna:
    - X: lista de pontos x_i
    - Y: lista de aproximações y_i
    """
    h = (x_fim - x0) / n  # tamanho do passo
    X = [x0]
    Y = [y0]

    for i in range(n):
        x_i = X[-1]
        y_i = Y[-1]

        # Cálculo dos k's
        k1 = h * f(x_i, y_i)
        k2 = h * f(x_i + h/2, y_i + k1/2)
        k3 = h * f(x_i + h/2, y_i + k2/2)
        k4 = h * f(x_i + h, y_i + k3)

        # Atualiza y pelo método RK4
        y_novo = y_i + (k1 + 2*k2 + 2*k3 + k4)/6
        x_novo = x_i + h

        # Armazena os valores
        X.append(x_novo)
        Y.append(y_novo)
    
    return X, Y


# Executa a função principal
executar_rk4_pvi_mod()
