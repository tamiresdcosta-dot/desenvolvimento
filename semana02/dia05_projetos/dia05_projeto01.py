# criar uma lista vazia
tarefas_sprint = []

# adicionando itens à lista com .append()
# nota: o append() só adiciona um item por vez
tarefas_sprint.append("JavaScript")
tarefas_sprint.append("Python")
tarefas_sprint.append("C++")
tarefas_sprint.append("C#")

# removendo um item da lista com .remove()
tarefas_sprint.remove("C#")

# checando a quantidade de itens na lista com len()
# lembrando que tamanho (length) é != de maior índez
# nesse caso, a quantidade é 3 (pois um foi removido) e o maior índex é 2 (0, 1, 2)
quantidade = len(tarefas_sprint)
print()
print("--- TOTAL DE TAREFAS ---")
print("------------------------")
print(f"Total atual: {quantidade}")
print("------------------------")
print()

# exibindo os itens da lista com for()
print("--- LISTA DE TAREFAS ---")
print("------------------------")
for tarefa in tarefas_sprint:
    print(f"Tarefa: {tarefa}")
print("------------------------")
print()