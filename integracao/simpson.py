import math
import numpy as np

def executar_simpson():
    # Entrada da função
    print("\nDigite a função (use 'x' como variável, ex: 'math.exp(-x**2)'): ")
    f_str = input("f(x) = ")
    # Avalia a função como lambda usando math e numpy
    f = lambda x: eval(f_str, {'x': x, 'math': math, 'np': np}) 

    # Entrada dos limites e número de subintervalos
    try:
        a = float(input("Limite inferior a: "))
        b = float(input("Limite superior b: "))
        n = int(input("Número de subintervalos n (PAR e > 0): "))
        if n <= 0 or n % 2 != 0:
            print("Erro: n deve ser positivo e PAR.")  # Simpson exige n par
            return
    except ValueError:
        print("Entrada inválida. Use números válidos para a, b e n.")
        return

    # Cálculo da integral
    try:
        integral = simpson_1_3(f, a, b, n)
        print("\n--- Resultado ---")
        print(f"Integral aproximada de f(x) no intervalo [{a}, {b}] com n={n}: {integral:.8f}")
    except Exception as e:
        print(f"Erro durante o cálculo: {e}")


def simpson_1_3(f, a, b, n):
    """
    Implementa a regra de Simpson 1/3 para integração numérica.
    """
    h = (b - a) / n               # tamanho do subintervalo
    x = np.linspace(a, b, n + 1)  # pontos x
    y = [f(xi) for xi in x]       # f(x) em cada ponto

    # soma dos valores em índices ímpares e pares (exceto extremos)
    soma_impares = sum(y[i] for i in range(1, n, 2))
    soma_pares = sum(y[i] for i in range(2, n, 2))
    
    # fórmula de Simpson 1/3
    return (h / 3) * (y[0] + y[-1] + 4 * soma_impares + 2 * soma_pares)


executar_simpson()
