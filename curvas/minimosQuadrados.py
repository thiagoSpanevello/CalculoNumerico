import numpy as np

def executar_minimos_quadrados():
    """
    Função principal que faz o ajuste linear por mínimos quadrados.
    Solicita os pontos, calcula os coeficientes e exibe o resultado.
    """
    print("Ajuste Linear por Mínimos Quadrados")

    # Entrada do número de pontos
    try:
        n = int(input("\nDigite o número de pontos (n ≥ 2): "))
        if n < 2:
            print("São necessários pelo menos 2 pontos.")
            return
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
        return

    # Entrada dos pontos (x, y)
    X = []
    Y = []
    print("\n--- Entrada dos Pontos (x, y) ---")
    for i in range(n):
        while True:
            try:
                entrada = input(f"Ponto {i+1} (x y): ").split()
                if len(entrada) != 2:
                    print("Erro: Forneça exatamente 2 valores (x e y).")
                    continue
                x_val, y_val = map(float, entrada)
                X.append(x_val)
                Y.append(y_val)
                break
            except ValueError:
                print("Erro: Valores devem ser numéricos.")

    # Cálculo dos coeficientes da reta de melhor ajuste
    try:
        a0, a1 = minimos_quadrados_linear(X, Y)

        print("\n--- Resultado do Ajuste ---")
        print(f"Coeficiente Linear (Intercepto): a0 = {a0:.6f}")
        print(f"Coeficiente Angular (Inclinação): a1 = {a1:.6f}")
        print(f"Reta de Melhor Ajuste: y = {a0:.6f} + {a1:.6f}x")

    except ValueError as e:
        print(f"\nErro: {e}")


def minimos_quadrados_linear(X, Y):
    """
    Calcula os coeficientes da reta y = a0 + a1*x pelo método dos mínimos quadrados.
    
    Parâmetros:
    - X: lista ou array de valores x
    - Y: lista ou array de valores y

    Retorna:
    - a0: coeficiente linear (intercepto)
    - a1: coeficiente angular (inclinação)
    """
    X = np.array(X, dtype=float)
    Y = np.array(Y, dtype=float)
    n = len(X)

    # Somatórios necessários
    soma_x = np.sum(X)
    soma_y = np.sum(Y)
    soma_x2 = np.sum(X**2)
    soma_xy = np.sum(X * Y)

    # Verifica se todos os X são iguais (denominador = 0)
    denominador = n * soma_x2 - soma_x**2
    if denominador == 0:
        raise ValueError("Todos os valores de X são iguais. Regressão impossível.")

    # Fórmulas dos coeficientes
    a1 = (n * soma_xy - soma_x * soma_y) / denominador
    a0 = (soma_y - a1 * soma_x) / n

    return a0, a1


# Executa a função principal
executar_minimos_quadrados()
