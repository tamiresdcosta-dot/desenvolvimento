# o contador regressivo de lançamento

# criando o loop com for
# usando a função range com 3 parâmtros

for num in range(10, 0, -1):
    print(f"Lançamento em {num} segundos...")
print("Foguete não tem ré! O foguete da nossa Startup está oficialmente no ar!")

# a função range() pode receber até 3 parãmetros
# o primero: define o inicio da contagem, nosso caso, o 10
# o segundo: define o fim da contagem, porém, não exibe o último número. Nosso caso, o 0 (parando no 1)
# o terceiro: define de quanto em quanto a contagem avança ou retrocede, nosso caso, -1 (retrocede de um em um)