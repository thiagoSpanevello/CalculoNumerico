import math

def executar_cordas_mod():
    # Entrada da função
    print("Digite a função (use 'x' como variável, ex: 'x**3 - 9*x + 3'):")
    f_input = input("f(x) = ")
    f = lambda x: eval(f_input, {'x': x, 'math': math})  # cria função numérica a partir da string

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
        print("Opção inválida. Use um número.")
        return

    # Chamada do método Regula Falsi de acordo com a opção
    if opcao == 1:
        tol = float(input("Tolerância = "))
        regula_falsi(f, a, b, tolerancia=tol, max_iter=1000)
    elif opcao == 2:
        n_iter = int(input("Número de iterações = "))
        regula_falsi(f, a, b, tolerancia=1e-8, max_iter=n_iter)
    elif opcao == 3:
        regula_falsi(f, a, b)  # critério padrão
    else:
        print("Opção inválida.")


def regula_falsi(f, a, b, tolerancia=1e-6, max_iter=100):
    # Verificação do intervalo inicial
    if f(a) * f(b) >= 0:
        print("Não é possível garantir raiz no intervalo, pois f(a) * f(b) >= 0.")
        return None

    c_ant = a  # armazena valor anterior da raiz
    for k in range(max_iter):
        try:
            # Fórmula do Regula Falsi
            c = (a*f(b) - b*f(a)) / (f(b) - f(a))
        except ZeroDivisionError:
            print("Divisão por zero: f(b) - f(a) = 0. Método falhou.")
            return None

        erro = abs(c - c_ant)  # erro absoluto entre iterações

        # Critério de parada
        if erro < tolerancia or abs(b - a) < tolerancia:
            break

        # Atualiza intervalo com base no sinal da função
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

        c_ant = c  # atualiza c_ant para a próxima iteração

    # Saída final
    print("\n--- Resultado ---")
    print(f"Raiz aproximada: {c}")
    print(f"Iterações realizadas: {k+1}")
    print(f"Erro estimado: {erro}")

    return c


# Executa o método
executar_cordas_mod()
