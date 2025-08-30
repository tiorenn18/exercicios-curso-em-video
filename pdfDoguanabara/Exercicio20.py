''' 20) Desenvolva um programa que leia um número inteiro e mostre se ele é PAR ou ÍMPAR. '''
print('-------Impar-ou-par?-------')
numero = int(input('Digite um Numero: '))

if numero % 2 == 0:
    print(f'[ {numero} ] É um numero par. ')
else:
    print(f'[ {numero} ] É um numero impar. ')