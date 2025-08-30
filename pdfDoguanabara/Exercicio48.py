''' 48) Faça um programa que leia 7 números inteiros e no final mostre o somatório
entre eles. '''

i = 0
num = 0

while i < 7:
    print()
    numdig = int(input('Digite um valor para somar: '))
    soma = num + numdig
    num = soma
    i += 1
    
print(f'{soma}')