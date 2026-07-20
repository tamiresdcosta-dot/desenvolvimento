# Validador de Cupom de Desconto da Startup

# solicitando o valor total da compra
# convertendo o valor de str para float
valor_total = float(input("Insira o valor da sua compra: "))

# solicitando o nome do cupom de desconto
nome_cupom = input ("Insira o nome do seu cupom: ")

# condição para aplicar o desconto
if nome_cupom == "STARTUP10":
    print("Você recebeu 10%/ de desconto na sua compra!")
    # cálculo de desconto
    desconto = valor_total * 0.1
    print(f"Valor final: {desconto}")

# elif - condição alternativa
elif nome_cupom == "QUEROANUIDADE":
    print("Desconto especial de plano anual ativado!")

# else - condição if anterior negada
else:
    print(f"Valor final: {valor_total}")