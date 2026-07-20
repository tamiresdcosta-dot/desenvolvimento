# conversos de moedas para investimentos

# criar função com def e receber valor com parâmetro
def converter_real_para_dolar(valor_real):
    cotacao_dolar = 5.0
    # cálculo de conversão de real para dolar
    valor_dolar = valor_real / cotacao_dolar
    # retorna o valor convertido
    return valor_dolar

# corpo principal do programa
# recebe o valor do usuáro
valor_real = float(input("Insira o valor em reais: "))
# chama a função para executar a conversão
valor_dolar = converter_real_para_dolar(valor_real)
# exibe o resultado retornado pea função
# nota: :.2f é para formatar o valor com duas casas decimais
print("----------------------------------------")
print(f"O valor em dólares é: {valor_dolar:.2f}")
print("----------------------------------------")