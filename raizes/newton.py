from sympy import symbols, diff, lambdify, cos, sin, exp, log, tan, pi

def executar_newton_mod():
    # Entrada da função
    print("\nDigite a função (use 'x' como variável, ex: 'x**3 - 9*x + 3'): ")
    f_input = input("f(x) = ")

    # Chute inicial
    try:
        x0 = float(input("\nChute inicial x0 = "))
    except ValueError:
        print("Erro: chute inicial deve ser um número.")
        return

    # Transformação da string em função simbólica
    try:
        x = symbols('x')
        simbolos = {
            'x': x,
            'cos': cos, 'sin': sin, 'tan': tan,
            'exp': exp, 'log': log, 'pi': pi
        }
        f_sim = eval(f_input, {}, simbolos)  # função simbólica
        df_sim = diff(f_sim, x)               # derivada simbólica
        f = lambdify(x, f_sim, 'math')       # função numérica
        df = lambdify(x, df_sim, 'math')     # derivada numérica
        print(f"\nDerivada calculada automaticamente: f'(x) = {df_sim}")
    except Exception as e:
        print(f"Erro ao processar a função: {e}")
        return

    # Escolha do critério de parada
    print("\nEscolha o critério de parada:")
    print("1 - Por tolerância")
    print("2 - Por número de iterações")
    print("3 - Critério padrão (1e-6, 100)")

    try:
        opcao = int(input("Opção: "))
    except:
        print("Opção inválida.")
        return

    # Chamada do método Newton com base na opção
    if opcao == 1:
        tol = float(input("Informe a tolerância: "))
        metodo_newton(f, df, x0, tolerancia=tol, max_iter=1000)
    elif opcao == 2:
        n_iter = int(input("Número de iterações: "))
        metodo_newton(f, df, x0, tolerancia=1e-8, max_iter=n_iter)
    elif opcao == 3:
        metodo_newton(f, df, x0)
    else:
        print("Opção inválida.")


def metodo_newton(f, df, x_inicial, tolerancia=1e-6, max_iter=100):
    """
    Implementa o método de Newton-Raphson
    - f: função f(x)
    - df: derivada f'(x)
    - x_inicial: chute inicial
    - tolerancia: critério de convergência
    - max_iter: número máximo de iterações
    """
    x_atual = x_inicial

    for k in range(max_iter):
        try:
            fx = f(x_atual)
            dfx = df(x_atual)
        except:
            print("Erro ao avaliar a função. Verifique o chute inicial.")
            return None

        # Evita divisão por zero
        if abs(dfx) < 1e-12:
            print("Derivada muito próxima de zero. Método falhou.")
            return None

        # Fórmula de Newton
        x_prox = x_atual - fx / dfx
        erro = abs(x_prox - x_atual)

        # Critério de parada por tolerância
        if erro < tolerancia:
            x_atual = x_prox
            break

        x_atual = x_prox

    else:
        # Se atingir o máximo de iterações sem convergência
        print(f"Máximo de iterações ({max_iter}) atingido sem convergência.")

    # Saída final
    print("\n--- Resultado ---")
    print(f"Raiz aproximada: {x_prox}")
    print(f"Iterações realizadas: {k+1}")
    print(f"Erro estimado: {erro}")

    return x_prox


# Executa o método
executar_newton_mod()
