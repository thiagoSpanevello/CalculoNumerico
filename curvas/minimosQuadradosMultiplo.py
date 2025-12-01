import numpy as np

def executar_minimos_quadrados_multiplo():
    """
    Função principal que realiza Regressão Linear Múltipla usando o método dos mínimos quadrados.
    Solicita os dados, calcula os coeficientes e exibe o modelo de regressão.
    """
    print("Regressão Linear Múltipla (Mínimos Quadrados)")
    
    # Entrada do número de observações e número de variáveis independentes
    try:
        n = int(input("\nNúmero de observações (n ≥ 2): "))
        m = int(input("Número de variáveis independentes (m ≥ 1): "))
        if n < 2 or m < 1 or n <= m:
            print("Erro: n deve ser ≥2, m ≥1 e n > m.")
            return
    except ValueError:
        print("Erro: digite números inteiros válidos.")
        return

    # Entrada dos dados (X1, X2, ..., Xm e Y)
    X_data = []
    Y = []
    print("\n--- Digite os dados ---")
    print(f"Para cada observação, digite {m} valores de X e 1 valor de Y, separados por espaço.")
    
    for i in range(n):
        while True:
            try:
                valores = list(map(float, input(f"Observação {i+1}: ").split()))
                if len(valores) != m + 1:
                    print(f"Erro: forneça exatamente {m+1} valores.")
                    continue
                X_data.append(valores[:m])  # Variáveis independentes
                Y.append(valores[m])        # Variável dependente
                break
            except ValueError:
                print("Erro: todos os valores devem ser numéricos.")

    # Monta a matriz X com coluna de 1s para o intercepto
    X = np.hstack((np.ones((n,1)), np.array(X_data)))
    Y = np.array(Y).reshape(n,1)

    # Cálculo dos coeficientes (a0, a1, ..., am)
    try:
        coef = minimos_quadrados_multiplo(X, Y)
        print("\n--- Coeficientes ---")
        equacao = f"y = {coef[0,0]:.6f}"
        print(f"a0 (intercepto) = {coef[0,0]:.6f}")
        for i in range(1, m+1):
            print(f"a{i} (x{i}) = {coef[i,0]:.6f}")
            equacao += f" + {coef[i,0]:.6f}x{i}"
        print(f"\nModelo de regressão: {equacao}")
    except np.linalg.LinAlgError:
        # Caso a matriz X^T X seja singular (colunas linearmente dependentes)
        print("Erro: matriz X^T X é singular (dependência linear entre variáveis).")

def minimos_quadrados_multiplo(X, Y):
    """
    Calcula os coeficientes da regressão linear múltipla pelo método dos mínimos quadrados.
    
    Fórmula: coef = (X^T X)^(-1) X^T Y
    
    Parâmetros:
    - X: matriz das variáveis independentes (com coluna de 1s para o intercepto)
    - Y: vetor (ou matriz coluna) da variável dependente
    
    Retorna:
    - coef: vetor coluna com os coeficientes [a0, a1, ..., am]
    """
    return np.linalg.inv(X.T @ X) @ (X.T @ Y)

# Executa a função principal
executar_minimos_quadrados_multiplo()
