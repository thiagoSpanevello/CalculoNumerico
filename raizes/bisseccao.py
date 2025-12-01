import math

def executar_bisseccao_mod():
    # Entrada da função pelo usuário
    print("\nDigite a função (use 'x' como variável, ex: 'x**3 - 9*x + 3'):")
    f_input = input("f(x) = ")
    f = lambda x: eval(f_input, {'x': x, 'math': math})  
    # cria função numérica a partir da string. Permite usar funções de math, ex: math.sin(x)

    # Entrada do intervalo [a, b]
    print("\nInforme o intervalo [a, b]:")
    a = float(input("a = "))
    b = float(input("b = "))

    # Escolha do critério de parada
    print("\nEscolha o critério de parada:")
    print("1 - Por tolerância")
    print("2 - Por número de iterações")
    print("3 - Critério padrão (1e-6, 100)")

    try:
        opcao = int(input("Opção: "))
    except ValueError:
        print("Opção inválida.")
        return

    # Chamadas do método bissecção conforme opção
    if opcao == 1:
        tol = float(input("Informe a tolerância: "))
        bisseccao(f, a, b, tolerancia=tol, max_iter=1000)
    elif opcao == 2:
        n_iter = int(input("Número de iterações: "))
        bisseccao(f, a, b, tolerancia=1e-8, max_iter=n_iter)
    elif opcao == 3:
        bisseccao(f, a, b)  # critério padrão
    else:
        print("Opção inválida.")


def bisseccao(f, a, b, tolerancia=1e-6, max_iter=100):
    # Verificação do intervalo inicial
    if f(a) * f(b) >= 0:
        print("Não é possível garantir raiz no intervalo, pois f(a) * f(b) >= 0.")
        return None

    for k in range(max_iter):
        c = (a + b) / 2  # ponto médio do intervalo
        erro = abs(b - a)  # largura do intervalo (critério de parada por tolerância)

        # Critério de parada
        if erro < tolerancia:
            break

        # Atualiza intervalo
        if f(a) * f(c) < 0:
            b = c  # raiz está entre a e c
        else:
            a = c  # raiz está entre c e b

    # Resultado final
    print("\n--- Resultado ---")
    print(f"Raiz aproximada: {c}")
    print(f"Iterações realizadas: {k+1}")
    print(f"Erro estimado: {erro}")

    return c


# Executa o método
executar_bisseccao_mod()
