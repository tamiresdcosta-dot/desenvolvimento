# Exercício 02 - Dia 02
# Divisão de despesas da equipe

# Solicitando o valor da despesa e o número de membros da equipe
valor_despesa = float(input("Digite o valor total da despesa: "))
qnt_membros = int(input("Digite o número de membros da equipe: "))

# Cálculo de divisão da despesa
desp_dividida = valor_despesa / qnt_membros

# Exibir valor final + mensagem personalizada
print(f"O valor final que cada membro da equipe deve pagar é de {desp_dividida} reais.")
