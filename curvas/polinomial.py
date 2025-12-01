import numpy as np

def executar_ajuste_polinomial():
    """
    Função principal que realiza ajuste polinomial via Mínimos Quadrados
    sem usar np.vander. Solicita os pontos de dados, grau do polinômio,
    calcula os coeficientes e imprime o polinômio ajustado.
    """
    print("Ajuste Polinomial por Mínimos Quadrados (sem np.vander)\n")
    
    # Entrada do número de pontos e do grau do polinômio
    try:
        n = int(input("Número de pontos de dados (n ≥ 2): "))
        if n < 2:
            print("É necessário pelo menos 2 pontos.")
            return
        
        m = int(input("Grau do polinômio (m < n): "))
        if m < 1 or m >= n:
            print("O grau do polinômio deve ser ≥1 e menor que o número de pontos.")
            return
    except ValueError:
        print("Entrada inválida. Digite números inteiros.")
        return

    # Entrada dos pontos de dados (x, y)
    X_entrada, Y = [], []
    print("\n--- Entrada dos Pontos (x, y) ---")
    for i in range(n):
        while True:
            try:
                entrada = input(f"Ponto {i+1} - x y: ").split()
                if len(entrada) != 2:
                    print("Erro: forneça exatamente 2 valores (x e y).")
                    continue
                x_val, y_val = map(float, entrada)
                X_entrada.append(x_val)
                Y.append(y_val)
                break
            except ValueError:
                print("Erro: valores devem ser numéricos.")

    # Converter listas em arrays do numpy
    X_entrada = np.array(X_entrada, dtype=float)
    Y = np.array(Y, dtype=float).reshape(n, 1)

    # Construir manualmente a matriz de Vandermonde X
    # Cada coluna corresponde a uma potência de x: [1, x, x^2, ..., x^m]
    X = np.zeros((n, m+1))
    for i in range(n):
        for j in range(m+1):
            X[i, j] = X_entrada[i]**j

    try:
        # Resolver o sistema normal dos mínimos quadrados: (X^T X) coef = X^T Y
        coef = np.linalg.solve(X.T @ X, X.T @ Y)

        # Exibir os resultados
        print("\n--- Resultado do Ajuste ---")
        equacao = f"P(x) = {coef[0,0]:.6f}"
        for i in range(1, m+1):
            print(f"a{i} (x^{i}): {coef[i,0]:.6f}")
            equacao += f" + {coef[i,0]:.6f}x^{i}"
        print(f"\nPolinômio de Melhor Ajuste (Grau {m}):\n{equacao}")

    except np.linalg.LinAlgError:
        # Captura o erro caso X^T X seja singular (colunas linearmente dependentes)
        print("Erro: matriz X^T X é singular. O sistema não pode ser resolvido.")

# Executar a função principal
executar_ajuste_polinomial()
