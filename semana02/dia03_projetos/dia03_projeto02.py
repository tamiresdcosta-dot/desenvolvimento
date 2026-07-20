# Sistema de liberação de crédito

# solicitando o faturameto mensal
# convertedo o valor str para float
fat_mensal = float(input("Insira o valor do faturamento mensal: "))

# checando as dívidas
possui_dividas = int(input("Sua Startup possui dívidas? 1 = Sim e 0 = Não: "))

# solicitando o número de meses
meses = int(input("Insira o número de meses que sua Startup existe: "))

# criando condições com if, elif e else
# condição and, todas as condições devem ser True
if fat_mensal >= 5000 and possui_dividas == 0 and meses > 6:
    print("Crédito aprovado!")
elif fat_mensal > 50000:
    print("Crédito aprovado!")
else:
    print("Crédito reprovado!")