'''32) [DESAFIO] Crie um jogo onde o computador vai sortear um número entre 1 e 5 o
jogador vai tentar descobrir qual foi o valor sorteado. '''

import random

numeroAleatorio = random.randint(1, 5)
numeroJogador = int(input('fale um numero de 1 a 5 que você acha que foi sorteado: '))

print()

if numeroJogador >= 1 and numeroJogador <= 5:
    if numeroJogador == numeroAleatorio:
        print(f'PARABENS Você acertou Numero aleatorio era: {numeroAleatorio}')
    else: 
        print(f'É uma pena você errou, o Numero aleatorio era: {numeroAleatorio}')
else:
    print('este numero não é invalido, escolha um numero entre 1 e 5.')
    exit()