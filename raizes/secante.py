import math

def executar_secante_mod():
    # Introdução e entrada da função
    print("\nDigite a função (use 'x' como variável, ex: 'x**3 - 9*x + 3'): ")
    f_input = input("f(x) = ")
    # Cria a função a partir da string inserida pelo usuário
    funcao = lambda x: eval(f_input, {'x': x, 'math': math})

    # Chutes iniciais x0 e x1
    try:
        x0 = float(input("\nPrimeiro chute (x0) = "))
        x1 = float(input("Segundo chute (x1) = "))
    except ValueError:
        print("Erro: chute inicial deve ser um número.")
        return

    # Escolha do critério de parada
    print("\nEscolha o critério de parada:")
    print("1 - Por tolerância")
    print("2 - Por número de iterações")
    print("3 - Critério padrão (tolerância=1e-6, máximo 100)")

    try:
        opcao = int(input("Opção: "))
    except ValueError:
        print("Opção inválida.")
        return

    # Chamadas do método da secante com base na opção escolhida
    if opcao == 1:
        tol = float(input("Informe a tolerância: "))
        metodo_secante(funcao, x0, x1, tolerancia=tol, max_iter=1000)
    elif opcao == 2:
        n_iter = int(input("Número máximo de iterações: "))
        metodo_secante(funcao, x0, x1, tolerancia=1e-8, max_iter=n_iter)
    elif opcao == 3:
        metodo_secante(funcao, x0, x1)
    else:
        print("Opção inválida.")


def metodo_secante(f, x_ant, x_atual, tolerancia=1e-6, max_iter=100):
    """
    Implementa o método da secante para encontrar raízes de f(x)
    - f: função f(x)
    - x_ant, x_atual: chutes iniciais
    - tolerancia: critério de convergência
    - max_iter: número máximo de iterações
    """
    for k in range(max_iter):
        try:
            f_atual = f(x_atual)
            f_ant = f(x_ant)
        except Exception:
            print("Erro ao avaliar a função. Verifique o domínio.")
            return None

        # Evita divisão por zero
        if abs(f_atual - f_ant) < 1e-12:
            print("Denominador muito próximo de zero. Método falhou.")
            return None

        # Fórmula da secante
        x_prox = x_atual - f_atual * (x_atual - x_ant) / (f_atual - f_ant)
        erro = abs(x_prox - x_atual)

        # Critério de parada baseado na tolerância
        if erro < tolerancia:
            x_atual = x_prox
            break

        # Atualiza valores para a próxima iteração
        x_ant = x_atual
        x_atual = x_prox

    else:
        # Caso atinja o número máximo de iterações
        print(f"Máximo de iterações ({max_iter}) atingido sem convergência.")

    # Resultado final
    print("\n--- Resultado ---")
    print(f"Raiz aproximada: {x_prox}")
    print(f"Iterações realizadas: {k + 1}")
    print(f"Erro estimado: {erro}")

    return x_prox


# Executa o método
executar_secante_mod()
