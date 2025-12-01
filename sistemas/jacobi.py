import numpy as np

def metodo_jacobi():
    print("\n=== Resolução de Sistemas pelo Método de Jacobi ===")

    # Entrada do número de incógnitas
    try:
        n = int(input("Quantas incógnitas o sistema possui? "))
        if n < 1:
            print("O valor deve ser maior que zero.")
            return
    except ValueError:
        print("Digite um número inteiro válido.")
        return

    # Entrada das equações
    coef = []          # Matriz de coeficientes A
    termos_ind = []    # Vetor de termos independentes b

    print("\nInsira os coeficientes e o termo independente de cada equação:")

    for i in range(n):
        while True:
            entrada = input(f"Eq {i+1}: ").split()
            if len(entrada) != n + 1:
                print(f"São necessários {n+1} números. Tente novamente.")
                continue
            try:
                valores = list(map(float, entrada))
                coef.append(valores[:-1])       # Coeficientes da linha
                termos_ind.append(valores[-1])  # Termo independente
                break
            except ValueError:
                print("Use apenas valores numéricos.")

    # Vetor chute inicial x0
    while True:
        tentativa = input("\nForneça o vetor inicial (ex: 0 0 0): ").split()
        if len(tentativa) != n:
            print(f"O vetor deve conter {n} elementos.")
            continue
        try:
            x_atual = np.array(list(map(float, tentativa)))
            break
        except ValueError:
            print("Chute inicial inválido.")

    # Entrada de tolerância e máximo de iterações
    try:
        toler = float(input("Tolerância desejada: "))  # critério de parada
        limite = int(input("Máximo de iterações: "))
    except ValueError:
        print("Parâmetros inválidos.")
        return

    # Chama função iterativa de Jacobi
    solucao = jacobi_iterativo(coef, termos_ind, x_atual, toler, limite)

    if solucao is not None:
        print("\n--- Resultado Final ---")
        for i, val in enumerate(solucao, 1):
            print(f"x{i} = {val:.6f}")


def jacobi_iterativo(A, b, x0, tol, max_it):
    """
    Implementa a iteração de Jacobi:
    - A: matriz de coeficientes
    - b: vetor de termos independentes
    - x0: vetor inicial (chute)
    - tol: tolerância para convergência
    - max_it: número máximo de iterações
    """
    A = np.array(A, float)
    b = np.array(b, float)
    n = len(A)
    x_old = x0.copy()  # vetor da iteração anterior

    for it in range(1, max_it + 1):
        x_new = np.zeros(n)

        for i in range(n):
            if A[i, i] == 0:
                print("\nErro: Diagonal possui zero — Jacobi não pode continuar.")
                return None

            # Soma de A[i,j] * x_old[j] para j != i
            soma = sum(A[i, j] * x_old[j] for j in range(n) if j != i)
            # Fórmula de Jacobi
            x_new[i] = (b[i] - soma) / A[i, i]

        # Norma infinita para medir o erro
        erro = np.linalg.norm(x_new - x_old, ord=np.inf)

        # Critério de parada
        if erro < tol:
            print(f"\nConvergência obtida na iteração {it}.")
            print(f"Erro (norma infinita): {erro:.8f}")
            return x_new

        x_old = x_new  # atualiza o vetor para próxima iteração

    # Se não convergir
    print("\nAviso: número máximo de iterações atingido.")
    print(f"Erro final: {erro:.8f}")
    return x_old


# Executa o método
metodo_jacobi()
