''' 83) [DESAFIO] Crie uma lógica que preencha um vetor de 20 posições com números
aleatórios (entre 0 e 99) gerados pelo computador. Logo em seguida, mostre os
números gerados e depois coloque o vetor em ordem crescente, mostrando no final
os valores ordenados. '''

import random

numeros = []


for i in range (20):
    num = random.randint(0, 99)
    numeros.append(num)

numerosCres = sorted(numeros, reverse = False)

print('------------ NUMEROS GERADOS')
print(f'Numeros gerados: {numeros}')
print()
print()
print('---------- NUMEROS ORGANIZADOS')
print(f'Organizado: {numerosCres}')