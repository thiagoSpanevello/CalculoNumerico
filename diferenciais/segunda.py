import math
import numpy as np

def executar_rk2_mod():
    """
    Interface para resolver um PVI dy/dx = f(x, y) usando RK2 (Heun/Meio-passo).
    """
    print("\nResolvendo PVI dy/dx = f(x, y) pelo Método Runge-Kutta 2ª ordem (Heun/Meio-passo)")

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

    # Chama a função RK2
    X, Y = rk2(f, x0, y0, x_fim, n)
    h = (x_fim - x0) / n

    # Exibe os resultados
    print("\n--- Resultado ---")
    print(f"Tamanho do passo h = {h:.6f}")
    print("\ni |    x_i    |    y_i (aprox.)")
    print("---|-----------|------------------")
    for i, (xi, yi) in enumerate(zip(X, Y)):
        print(f"{i:2} | {xi:10.6f} | {yi:15.6f}")
    print(f"\nValor aproximado y({x_fim:.6f}) = {Y[-1]:.6f}")


def rk2(f, x0, y0, x_fim, n):
    """
    Implementa o Método de Runge-Kutta de 2ª ordem (RK2, Heun / Meio-passo).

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

    for _ in range(n):
        # k1 é o incremento baseado no ponto atual
        k1 = h * f(X[-1], Y[-1])
        # k2 é o incremento usando o ponto intermediário (meio-passo)
        k2 = h * f(X[-1] + h / 2, Y[-1] + k1 / 2)

        # Atualiza y com k2 (Heun / RK2)
        y_novo = Y[-1] + k2
        x_novo = X[-1] + h

        # Armazena os novos valores
        X.append(x_novo)
        Y.append(y_novo)

    return X, Y


# Executa a função principal
executar_rk2_mod()
