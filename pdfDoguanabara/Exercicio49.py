''' 49) Crie um programa que leia 6 números inteiros e no final mostre quantos deles
são pares e quantos são ímpares '''

num = 0
i = 0
numpar = 0
numimpar = 0

while i < 6:
    num = int(input(f'{i+1}. digite um valor: '))
    if num % 2 == 0:
        numpar += 1
    else:
        numimpar += 1
    i += 1

print(f'Ao todo foram {numpar} numeros pares e {numimpar} numeros impares.')