import math

def euler_method(f, x0, y0, x_end, n_steps):
    """
    Implementa o Método de Euler para resolver EDOs y' = f(x, y)
    
    Parâmetros:
    - f: função f(x, y)
    - x0: valor inicial de x
    - y0: valor inicial de y
    - x_end: ponto final de x
    - n_steps: número de passos (quanto maior, mais preciso)

    Retorna:
    - X: lista de valores de x
    - Y: lista de valores aproximados de y
    """
    h = (x_end - x0) / n_steps          # tamanho do passo
    X = [x0 + i*h for i in range(n_steps + 1)]  # pontos x
    Y = [y0]                            # inicializa Y com a condição inicial

    # Iteração de Euler
    for i in range(n_steps):
        Y.append(Y[-1] + h * f(X[i], Y[-1]))  # y_{i+1} = y_i + h*f(x_i, y_i)
    
    return X, Y


def executar_euler_mod():
    """
    Interface de usuário para resolver EDOs com o método de Euler
    """
    print("\n--- Método de Euler ---")
    
    # Entrada da função pelo usuário
    f_str = input("Digite f(x, y) da EDO (ex: y):\n f(x, y) = ")
    f = lambda x, y: eval(f_str, {'x': x, 'y': y, 'math': math})
    
    # Condições iniciais e parâmetros
    x0 = float(input("Condição inicial x0: "))
    y0 = float(input("Condição inicial y0: "))
    x_end = float(input("Valor final x_end: "))
    n = int(input("Número de passos n: "))
    
    # Calcula a solução aproximada
    X, Y = euler_method(f, x0, y0, x_end, n)
    
    # Impressão organizada dos resultados
    print("\n--- Resultado ---")
    print(f"{'i':>3} | {'x_i':>10} | {'y_i (aprox.)':>15}")
    print("-"*34)
    for i, (xi, yi) in enumerate(zip(X, Y)):
        print(f"{i:>3} | {xi:>10.6f} | {yi:>15.6f}")
    
    # Valor final aproximado
    print(f"\nValor aproximado em x = {x_end:.6f} : y ≈ {Y[-1]:.6f}")


# Executar
executar_euler_mod()
