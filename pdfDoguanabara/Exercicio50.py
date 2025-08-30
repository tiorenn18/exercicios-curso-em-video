''' 50) Desenvolva um programa que faça o sorteio de 20 números entre 0 e 10 e
mostre na tela:
a) Quais foram os números sorteados
b) Quantos números estão acima de 5
c) Quantos números são divisíveis por 3 '''

import random

i = 0
numAcima5 = 0
div3 = 0

while i < 20:
    num = random.randint(1, 10)
    if num > 5:
        numAcima5 += 1
    elif num % 3 == 0:
        div3 += 1
    print(f'{num:^5}', end= '')
    i += 1

print()
print(f'\n Ao todo tem {numAcima5} numeros acima de 5 e {div3} numeros dividiveis por 3. ')