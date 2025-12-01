import numpy as np

def resolver_sistema_gauss():
    # ... (Seu código de entrada de dados) ...
    try:
        n = int(input("\nInforme a quantidade de variáveis do sistema: "))
        if n <= 0:
            print("O número deve ser maior que zero.")
            return
    except ValueError:
        print("Erro: entrada inválida. Use um número inteiro.")
        return

    coeficientes = [] 
    termos = []       

    for i in range(n):
        while True:
            try:
                dados = input(f"Equação {i + 1} - digite os {n} coeficientes e o termo independente (ex: x1 x2 x3 y): ").split()
                if len(dados) != n + 1:
                    print(f"Você precisa fornecer {n + 1} números. Tente novamente.")
                    continue

                numeros = [float(x) for x in dados]
                coeficientes.append(numeros[:n]) 
                print('linha{n}:  ', numeros[:n])
                termos.append(numeros[n])
                print('termo: ', numeros[n])
                break
            except ValueError:
                print("Todos os valores devem ser números. Tente novamente.")
            except Exception as e:
                print(f"Erro inesperado: {e}")
                return

    try:
        resultado = eliminacao_gauss(coeficientes, termos, n)
        if resultado is not None:
            print("\n--- Soluções ---")
            for idx, val in enumerate(resultado):
                print(f"x{idx + 1} = {val:.6f}")
    except Exception as e:
        print(f"Ocorreu um erro durante a resolução: {e}")


def eliminacao_gauss(A, b, n):
    M = np.array(A, dtype=float)
    vetor_b = np.array(b, dtype=float) # Não precisa de reshape, apenas um vetor 1D
    
    # Etapa de Eliminação (com Pivoteamento Parcial)
    for i in range(n):
        # Pivoteamento Parcial (encontrar e trocar a linha)
        linha_pivo = i
        for k in range(i + 1, n):
            if abs(M[k, i]) > abs(M[linha_pivo, i]):
                linha_pivo = k

        M[[i, linha_pivo]] = M[[linha_pivo, i]]
        vetor_b[[i, linha_pivo]] = vetor_b[[linha_pivo, i]]

        if M[i, i] == 0:
            print("\nSistema sem solução única (pivô zero).")
            return None

        # Zera os elementos abaixo do pivô
        for k in range(i + 1, n):
            fator = M[k, i] / M[i, i]
            
            # Aplica a subtração a toda a linha (colunas j de i a n-1)
            for j in range(i, n):
                M[k, j] -= fator * M[i, j]
                
            # Aplica a subtração ao vetor de resultados
            vetor_b[k] -= fator * vetor_b[i]
            
    # Etapa de Retro-substituição
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        soma = 0
        for j in range(i + 1, n):
            soma += M[i, j] * x[j]
            
        x[i] = (vetor_b[i] - soma) / M[i, i]
        
    return x


# Executa o método
resolver_sistema_gauss()