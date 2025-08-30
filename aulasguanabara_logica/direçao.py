print('---------------------------')
print(' Departamento de transito ')
print('---------------------------')

ano_atual = int(input('Ano atual: '))
ano_nasc = int(input('Ano de seu nascimento: '))
idade = ano_atual - ano_nasc

if idade >= 18 :
    print('-------------Dados--------------')
    print(f'Idade: {idade} anos')
    print('Está apto a tirar a carteira')
    print('--------------------------------')
    exit()
else :
    print('---------------------------------------------------')
    print(f'idade {idade} anos')
    print('menores de idade nao estão aptos a tirar a carteira')
    print('---------------------------------------------------')
    exit()