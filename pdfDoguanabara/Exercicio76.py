''' 76) Crie um programa que preencha automaticamente um vetor numérico com 7
números gerados aleatoriamente pelo computador e depois mostre os valores
gerados na tela. '''

import random 

vetor = []

for i in range (7):
    numalt = random.randint(0,10)
    vetor.append(numalt)
    
print(f'{vetor}')