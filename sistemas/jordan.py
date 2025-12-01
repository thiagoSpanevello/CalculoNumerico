import numpy as np

def resolver_gauss_jordan():
    print("\n=== Método de Gauss-Jordan ===")

    # Entrada do número de equações/variáveis
    try:
        quantidade = int(input("Informe o número de equações/variáveis: "))
        if quantidade < 1:
            print("Valor inválido. Deve ser maior que zero.")
            return
    except ValueError:
        print("Entrada inválida.")
        return

    matriz = []  # Coeficientes do sistema
    termos = []  # Termos independentes (lado direito da equação)

    print("\nForneça os coeficientes e o termo independente de cada equação:")

    for i in range(quantidade):
        while True:
            try:
                linha = input(f"Eq {i+1}: ").strip().split()

                # Verifica se a quantidade de valores bate com número de variáveis + 1
                if len(linha) != quantidade + 1:
                    print(f"Você deve digitar {quantidade + 1} números. Tente novamente.")
                    continue

                valores = list(map(float, linha))
                matriz.append(valores[:-1])  # coeficientes
                termos.append(valores[-1])   # termo independente
                break

            except ValueError:
                print("Todos os valores devem ser numéricos.")

    try:
        resultado = gauss_jordan(matriz, termos)

        if resultado is not None:
            print("\n--- Solução encontrada ---")
            for idx, val in enumerate(resultado):
                print(f"x{idx+1} = {val:.6f}")

    except Exception as erro:
        print("Erro durante o cálculo:", erro)


def gauss_jordan(matriz, termos):
    n = len(matriz)
    M = np.array(matriz, float)   # matriz de coeficientes
    b = np.array(termos, float).reshape(n, 1)  # coluna de termos independentes

    aug = np.hstack([M, b])  # matriz aumentada [M | b]

    for col in range(n):
        # Escolhe a linha do pivô (maior valor absoluto para estabilidade numérica)
        linha_pivo = max(range(col, n), key=lambda r: abs(aug[r, col]))

        if abs(aug[linha_pivo, col]) < 1e-12:
            print("O sistema não possui solução única (determinante = 0).")
            return None

        # Troca a linha do pivô para a posição correta
        aug[[col, linha_pivo]] = aug[[linha_pivo, col]]

        # Normaliza a linha do pivô para que o pivô seja 1
        piv = aug[col, col]
        aug[col] = aug[col] / piv

        # Zera todos os elementos da coluna do pivô nas outras linhas
        for r in range(n):
            if r != col:
                fator = aug[r, col]
                aug[r] -= fator * aug[col]

    return aug[:, -1]  # última coluna -> solução do sistema


resolver_gauss_jordan()