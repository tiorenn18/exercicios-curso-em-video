'''55) [DESAFIO] Vamos melhorar o jogo que fizemos no exercício 32. A partir de
agora, o computador vai sortear um número entre 1 e 10 e o jogador vai ter 4
tentativas para tentar acertar.'''

import random

numeroAleatorio = random.randint(1, 5)
i = 0

while i < 4:
    numeroJogador = int(input('fale um numero de 1 a 5 que você acha que foi sorteado: '))
    print()
    if numeroJogador >= 1 and numeroJogador <= 5:
        print(f'----- Tentativa numero {i + 1}')
        print()
        if numeroJogador == numeroAleatorio:
            exit(f'PARABENS Você acertou Numero aleatorio era: {numeroAleatorio}')
        else: 
            print(f'É uma pena você errou, Tente mais uma vez.')
            print()
        i += 1
    else:
        print('este numero não é invalido, escolha um numero entre 1 e 5.')
        exit()

print()
print(f'É uma pena você perdeu todas as tentativas, o Numero aleatorio era: {numeroAleatorio}')
