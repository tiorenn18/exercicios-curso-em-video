contador = 0
num_contador = int(input('quantas vezes você quer converter: '))
real = 0
dolar = 5.44
conversao_dolar = 0

while contador < num_contador:
    real = float(input('insira o valor em Reais para ser convertido para dolares: '))
    conversao_dolar = real / dolar

    print(f'A conversão para dolares é de: {conversao_dolar:.2f}')