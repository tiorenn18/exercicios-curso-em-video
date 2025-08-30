''' 80) Faça um algoritmo que preencha um vetor de 30 posições com números entre 1 e
15 sorteados pelo computador. Depois disso, peça para o usuário digitar um
número (chave) e seu programa deve mostrar em que posições essa chave foi
encontrada. Mostre também quantas vezes a chave foi sorteada. '''

import random

numeros = []
chave = 0
repetidos = []
posicao = []

for i in range (30):
    num = random.randint(1,15)
    numeros.append(int(num))

for i in range (30):
    chave = int(input('Digite um valor entre 1 e 15 para achar no vetor: '))
    if chave >= 1 and chave <= 15:
        posicao = [i for i, valor in enumerate(numeros) if valor == chave]
        if posicao:
            print(f'\nO número {chave} foi encontrado {len(posicao)} vezes nas posições: {posicao}')
        else:
            print(f'O numero {chave} não foi encontrado. ')
    else:
        print('ESTE NUMERO NÃO EXISTE NA LISTA, TENTE UM ENTRE 1 E 15.')
        print()