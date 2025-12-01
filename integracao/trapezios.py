import math
import numpy as np

def executar_trapezios():
    # Entrada da função pelo usuário
    print("\nDigite a função (use 'x' como variável, ex: 'math.sin(x)/x'): ")
    f_str = input("f(x) = ")
    # Avalia a função usando lambda; permite math e numpy
    f = lambda x: eval(f_str, {'x': x, 'math': math, 'np': np})

    # Entrada dos limites e número de subintervalos
    try:
        a = float(input("Limite inferior a: "))
        b = float(input("Limite superior b: "))
        n = int(input("Número de subintervalos n (positivo): "))
        if n <= 0:
            print("Erro: n deve ser positivo.")  # Trapézios exige n > 0
            return
    except ValueError:
        print("Entrada inválida. Use números válidos para a, b e n.")
        return

    # Cálculo da integral
    try:
        integral = trapezios(f, a, b, n)
        print("\n--- Resultado ---")
        print(f"Integral aproximada de f(x) no intervalo [{a}, {b}] com n={n}: {integral:.8f}")
    except Exception as e:
        print(f"Erro durante o cálculo: {e}")


def trapezios(f, a, b, n):
    """
    Implementa a regra dos Trapézios para integração numérica.
    """
    h = (b - a) / n                # tamanho do subintervalo
    x = np.linspace(a, b, n + 1)   # pontos x
    y = np.array([f(xi) for xi in x])  # f(x) em cada ponto

    # Fórmula dos trapézios:
    # ∫ ≈ h/2 * [f(x0) + 2(f(x1) + f(x2) + ... + f(x_{n-1})) + f(xn)]
    return (h / 2) * (y[0] + 2 * np.sum(y[1:-1]) + y[-1])


executar_trapezios()
