''' 21) Faça um algoritmo que leia um determinado ano e mostre se ele é ou não BISSEXTO.'''

ano = int(input('Em que ano estamos? '))

print()
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'[ {ano} ] É um ano bissexto.')
else: 
    print(f'[ {ano} ] Não é um ano bissexto.')