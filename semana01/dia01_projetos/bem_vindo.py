# solicitando inforações com input
nome_empresa = input("Digite o nome da empresa: ") 
fat_mensal = float(input("Digite o faturamento mensal: "))
qnt_funcionario = int(input("Digite a quantidade de funcionários: "))

# cálculo de faturamento anual
fat_anual = fat_mensal * 12

# exibindo texto personalizado final
print(f"Cadastro concluído! A empresa {nome_empresa} com {qnt_funcionario} funcionários projeta um faturamento anual de {fat_anual}")
