import math
import numpy as np

def executar_euler_pvi_mod():
    """
    Interface para o usuário resolver um PVI dy/dx = f(x, y) pelo Método de Euler.
    """
    print("\nResolvendo PVI dy/dx = f(x, y) pelo Método de Euler")
    
    # Entrada da função f(x, y) como string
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

    # Calcula a solução usando Euler
    X, Y = euler(f, x0, y0, x_fim, n)
    h = (x_fim - x0) / n

    # Impressão organizada dos resultados
    print("\n--- Resultado ---")
    print(f"Tamanho do passo h = {h:.6f}")
    print("\ni |    x_i    |    y_i (aprox.)")
    print("---|-----------|------------------")
    for i, (xi, yi) in enumerate(zip(X, Y)):
        print(f"{i:2} | {xi:10.6f} | {yi:15.6f}")
    print(f"\nValor aproximado y({x_fim:.6f}) = {Y[-1]:.6f}")


def euler(f, x0, y0, x_fim, n):
    """
    Implementa o Método de Euler para resolver PVI:
    y_{i+1} = y_i + h * f(x_i, y_i)
    
    Parâmetros:
    - f: função f(x, y)
    - x0, y0: condição inicial
    - x_fim: ponto final do intervalo
    - n: número de passos
    
    Retorna:
    - X: lista de pontos x_i
    - Y: lista de aproximações y_i
    """
    h = (x_fim - x0) / n
    X = [x0]
    Y = [y0]

    for i in range(n):
        # Atualiza y pelo Método de Euler
        y_novo = Y[-1] + h * f(X[-1], Y[-1])
        x_novo = X[-1] + h
        X.append(x_novo)
        Y.append(y_novo)
    
    return X, Y


# Executar
executar_euler_pvi_mod()
