# gerenciador de acesso da equipe

# criando uma lista com dados string
equipe = ["ana", "pedro"]

# solicitando o nome do membro da equipe
nome = input("-> Insira seu nome: ")
# criando condição de acesso com if/else
# utilizando operador lógico in para verificar se o item digitado existe na lista
if nome in equipe:
    print("Acesso liberado! Bem-vindo ao painel da Startup.")
else:
    print("Acesso negado! Desenvolvedor não cadastrado na equipe.")