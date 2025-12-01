import numpy as np

def iniciar_gauss_seidel():
    print("\n=== Método de Gauss-Seidel ===")

    # Entrada do número de variáveis/equações
    try:
        n = int(input("Quantidade de variáveis/equações: "))
        if n < 1:
            print("Valor inválido.")
            return
    except ValueError:
        print("Entrada inválida.")
        return

    matriz = []  # Matriz de coeficientes A
    termos = []  # Vetor de termos independentes b

    # Entrada dos coeficientes e termos independentes
    print("\n--- Informe os coeficientes ---")
    for i in range(n):
        while True:
            entrada = input(f"Linha {i+1}: ").split()
            if len(entrada) != n + 1:
                print(f"Erro: você deve digitar {n+1} valores.")
                continue
            try:
                linha = list(map(float, entrada))
            except ValueError:
                print("Erro: todos os valores devem ser numéricos.")
                continue

            matriz.append(linha[:-1])  # adiciona os coeficientes da linha
            termos.append(linha[-1])   # adiciona o termo independente
            break

    # Chute inicial do vetor x0
    while True:
        chute = input("\nInforme o chute inicial (ex: 0 0 0): ").split()
        if len(chute) != n:
            print(f"Erro: digite exatamente {n} valores.")
            continue
        try:
            x0 = np.array([float(v) for v in chute], dtype=float)
            break
        except ValueError:
            print("Erro: valores inválidos.")

    # Entrada da tolerância e máximo de iterações
    try:
        tol = float(input("Tolerância: "))    # critério de convergência
        max_it = int(input("Máximo de iterações: "))
    except ValueError:
        print("Erro nos parâmetros.")
        return

    # Chama o método iterativo de Gauss-Seidel
    solucao = metodo_gauss_seidel(matriz, termos, x0, tol, max_it)

    # Mostra a solução final
    print("\n=== Resultado Final ===")
    if solucao is not None:
        for i, valor in enumerate(solucao, start=1):
            print(f"x{i} = {valor:.6f}")


def metodo_gauss_seidel(A, b, x_inicial, tolerancia, limite):
    """
    Implementa o método iterativo de Gauss-Seidel
    - A: matriz de coeficientes
    - b: vetor de termos independentes
    - x_inicial: vetor inicial (chute)
    - tolerancia: critério de parada pelo erro
    - limite: máximo de iterações
    """
    A = np.array(A, float)
    b = np.array(b, float)
    x = np.copy(x_inicial)  # vetor atual

    for k in range(limite):
        novo_x = np.copy(x)  # vetor que será atualizado nesta iteração

        for i in range(len(A)):
            if A[i, i] == 0:
                print("Erro: pivô zero encontrado.")
                return None

            # Soma dos termos A[i,j]*x[j] (usando os valores mais recentes)
            soma = 0
            for j in range(len(A)):
                if j < i:
                    soma += A[i, j] * novo_x[j]  # usa valores já atualizados
                elif j > i:
                    soma += A[i, j] * x[j]       # usa valores antigos

            # Atualiza x[i] usando fórmula de Gauss-Seidel
            novo_x[i] = (b[i] - soma) / A[i, i]

        # Calcula o erro pela norma infinita
        erro = np.linalg.norm(novo_x - x, ord=np.inf)
        x = novo_x

        # Critério de parada
        if erro < tolerancia:
            print(f"\nConvergência na iteração {k+1}.")
            print(f"Erro final: {erro:.8f}")
            return x

    # Caso não converja dentro do número máximo de iterações
    print(f"\nAtingiu o máximo de {limite} iterações. Pode não ter convergido.")
    print(f"Erro final: {erro:.8f}")
    return x


# Executa o método
iniciar_gauss_seidel()
