''' 31) [DESAFIO] Crie um jogo de JoKenPo (Pedra-Papel-Tesoura) '''

print('----------------------------JOKENPO----------------------------')

jogador1 = str(input('Jogador 1 - Oque voce escolhe [pedra, papel, tesoura]: '))
jogador2 = str(input('jogador 2 - Oque voce escolhe [pedra, papel, tesoura]: '))

print()

if jogador1 == 'tesoura' and jogador2 == 'papel':
    print(f'O jogador 1 escolheu {jogador1} que ganha de {jogador2} do jogador 2')
    print(' ---- JOGADOR 1 É O VENCEDOR ---- ')
elif jogador1 == 'pedra' and jogador2 == 'tesoura':
    print(f'O jogador 1 escolheu {jogador1} que ganha de {jogador2} do jogador 2')
    print(' ---- JOGADOR 1 É O VENCEDOR ---- ')
elif jogador1 == 'papel' and jogador2 == 'pedra':
    print(f'O jogador 1 escolheu {jogador1} que ganha de {jogador2} do jogador 2')
    print(' ---- JOGADOR 1 É O VENCEDOR ---- ')
elif jogador1 == 'tesoura' and jogador2 == 'pedra':
    print(f'O jogador 2 escolheu {jogador2} que ganha de {jogador1} do jogador 1')
    print(' ---- JOGADOR 2 É O VENCEDOR ---- ')
elif jogador1 == 'pedra' and jogador2 == 'papel':
    print(f'O jogador 2 escolheu {jogador2} que ganha de {jogador1} do jogador 1')
    print(' ---- JOGADOR 2 É O VENCEDOR ---- ')
elif jogador1 == 'papel' and jogador2 == 'tesoura':
    print(f'O jogador 2 escolheu {jogador2} que ganha de {jogador1} do jogador 1')
    print(' ---- JOGADOR 2 É O VENCEDOR ---- ')


