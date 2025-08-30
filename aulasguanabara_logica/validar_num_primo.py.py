print('')
print('------------ é um número primo? -------------')
print('')

numero = int(input('digite um número: '))
contador = 1
dividiu = 0

if numero <= 0:
    print('insira um valor que seja maior que zero.')
    exit()

while contador < (numero + 1):
    if (numero % contador) == 0:
        dividiu += 1 
    contador += 1

if dividiu < 3:
    print('-------------------------------------')
    print(f'O número {numero} é um número primo.')
    print('-------------------------------------')
else:
    print('-----------------------------------------')
    print(f'O número {numero} não é um número primo.')
    print('-----------------------------------------')