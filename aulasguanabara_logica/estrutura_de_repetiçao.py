num = 0
soma = 0
resposta = ''

while resposta != 'nao':
    print(' digite um valor: ')
    num = float(input(''))
    soma += num

    resposta = str(input('quer continuar? [sim/nao]: '))

print (f' a soma de todos valores é de: {soma}')

