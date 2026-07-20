# o menu de controle financeiro

# declarando o valor da variável
saldo = 0.0
opcao = ""

# criando o laço com while
while opcao != "4":
    print("=================================")
    print("== MENU DE CONTROLE FINANCEIRO ==")
    print("=================================")
    print("1 - Registrar entrada")
    print("2 - Registrar saída")
    print("3 - Consultar saldo")
    print("4 - Encerrar")
    print("=================================")

    opcao = input("-> ESCOLHA UMA OPÇÃO: ")


    if opcao == "1":
        print()
        print("Opção 1 selecionada: Registrar entrada")
        print("-----------------------------------------------")
        entrada = float(input("-> INSIRA O VALOR DE ENTRADA: "))
        saldo = saldo + entrada
        print("-----------------------------------------------")
        print()
        print("-------------------------------------------")
        print(f"Sucesso! Você adicionou R${entrada} reais.")
        print(f"Seu saldo atual é de R${saldo} reais.")
        print("-------------------------------------------")
    elif opcao == "2":
        print()
        print("Opção 2 selecionada: Reistrar saída")
        print("--------------------------------------------")
        saida = float(input("-> INSERIR O VALOR DA SAÍDA: "))
        print("--------------------------------------------")
        if saida <= saldo:
            print("---------------------------------------")
            print(f"Sucesso! Você retirou R${saida} reais.")
            saida = saldo - saida
            print(f"Seu saldo atual é de R${saldo} reais.")
            print("---------------------------------------")
        else:
            print("Saldo insuficiente. Não é possível fazer a retirada.")
    elif opcao == "3":
        print()
        print("Opção 3 selecionada: Exibindo saldo")
        print("-------------------------------")
        print(f"Seu saldo atual é de R${saldo}")
        print("-------------------------------")
    elif opcao == "4":
        print()
        print("--------------------------")
        print("Encerrando menu financeiro")
        print("--------------------------")
    else:
        print()
        print("-------------------------------")
        print("Opção inválida. Tente ovamente!")
        print("-------------------------------")