# refatorando o banco de ideias da startup

# criando uma lista que armazena os projetos cadastrados
banco_projetos = []
opcao = "" # criando uma variável que armazena a opção do usuário

# inicio da função exibir menu
def exibir_menu(): # criando função que exibe o menu
    print()
    print("=== MENU DA STARTUP ===")
    print("1. Cadastrar projeto")
    print("2. Listar projetos")
    print("3. Sair")
    print()

    opcao = input("-> Escolha uma opção: ") # recebendo a opcao
    return opcao # retornando a opcao para o programa principal
# fim da função exibir menu


# inicio da função cadastrar projeto
def cadastrar_projeto(): # criando uma função que cadastra o projeto
    # recebendo os dados do projeto
    nome_projeto = input("-> Insira o nome do projeto: ")
    area_projeto = input("-> Insira a área do projeto: ")
    fat_projeto = float(input("-> Insira o faturamento do projeto: "))

    # criando um dicionário que armazena os dados do projeto
    projeto = {
        "nome": nome_projeto,
        "area":area_projeto,
        "faturamento": fat_projeto
    }
    banco_projetos.append(projeto) # adicionando os dados do projeto ao banco de projetos
    print("-------------------------------")
    print("Projeto cadastrado com sucesso!")
    print("-------------------------------")
# fim da função cadastrar projeto


# inicio da função listar projeto
def listar_projeto(): # criando função que liste os projetos cadastrados
    print()
    print("=== LISTA DE PROJETOS ===")
    print("-------------------------")
    if banco_projetos == []:
        print("A lista está vazia. Nenhum projeto cadastrado.")
    else:
        for projeto in banco_projetos:
            print(f"Nome do projeto: {projeto['nome']} | Área do projeto: {projeto['area']} | Faturamento do projeto: {projeto['faturamento']:.2f}")
# fim da função listar projetos


# corpo principal do programa
# criando um loop que executa o menu, cadastro e a lista de projetos
while opcao != "3":
    # chamando a função e armazenando o retorno do usuário na variável opcao
    opcao = exibir_menu() # opcao, nesse caso, se refere ao retorno da função exibir_menu
    if opcao == "1":
        cadastrar_projeto()
    elif opcao == "2":
        listar_projeto()
    elif opcao == "3":
        print("Encerrando programa.")
    else: # alternativa para opção que não está no menu
        print("Opção inválida. Tente novamente.")
#fim do programa