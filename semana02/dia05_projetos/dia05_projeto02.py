# painel de ideias da startup

#definindo variável
opcao = ""

#criando lista vazia
ideias = []

# criando menu interativo
# usando while
while opcao != "3":
    print()
    print("=== MENU DA STARTUP ===")
    print("-----------------------")
    print("1 - Adicionar ideia")
    print("2 - Lista ideias")
    print("3 - Sair")
    print("-----------------------")
    print

    opcao = input("-> ESCOLHA UMA OPÇÃO: ")

    if opcao == "1":
        print("-----------------------------------")
        # o .append adiciona um item a lista
        # erro anterior: sem o append a lista ideias se tornava uma variável string e guardava apenas o último valor
        ideias.append(input("-> INSIRA UMA NOVA IDEIA: "))
        print("-----------------------------------")
    elif opcao == "2":
            # criando uma lista enumerada com for() e enumerate()
            # enumerate criar uma lista enumerada retornando dois valores
            # o primeiro valor é o contador e o segundo é elemento da lista
            # o start = 1 define o valor inicial do contador
            for num, ideias in enumerate(ideias, start = 1):
                 print(f"{num} - {ideias}")
    else:
        print("Encerrando menu.")