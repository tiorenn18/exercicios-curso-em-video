import os 
def limparTela():
    os.system('cls' if os.name == 'nt' else 'clear')

matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]


def xs (a):
    if a > 0 and a < 10:
        match a:
            case 1:
                if matriz [0][0] != 'o':
                    matriz[0][0] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 2:
                if matriz [0][1] != 'o':
                    matriz[0][1] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 3:
                if matriz [0][2] != 'o':
                    matriz[0][2] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 4:
                if matriz [1][0] != 'o':
                    matriz[1][0] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 5:
                if matriz [1][1] != 'o':
                    matriz[1][1] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 6:
                if matriz [1][2] != 'o':
                    matriz[1][2] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 7:
                if matriz [2][0] != 'o':
                    matriz[2][0] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 8:
                if matriz [2][1] != 'o':
                    matriz[2][1] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 9:
                if matriz [2][2] != 'o':
                    matriz[2][2] = 'x'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
    else:
        print('Insira um valor valido. ')
    
    
        
def cs (a):
    if a > 0 and a < 10:
        match a:
            case 1:
                if matriz [0][0] != 'x':
                    matriz[0][0] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')

            case 2:
                if matriz [0][1] != 'x':
                    matriz[0][1] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 3:
                if matriz [0][2] != 'x':
                    matriz[0][2] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 4:
                if matriz [1][0] != 'x':
                    matriz[1][0] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 5:
                if matriz [1][1] != 'x':
                    matriz[1][1] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 6:
                if matriz [1][2] != 'x':
                    matriz[1][2] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 7:
                if matriz [2][0] != 'x':
                    matriz[2][0] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
            case 8:
                if matriz [2][1] != 'x':
                    matriz[2][1] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                            print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: !escreva um valor que nao esteja ocupado!')
            case 9:
                if matriz [2][2] != 'x':
                    matriz[2][2] = 'o'
                    for l in range (3):
                        for c in range(3):
                            print(f'{matriz[l][c]:^5}|', end='')
                        print()
                        print('-----+-----+-----|')
                else:
                    print(' ERRO: escreva um valor que nao esteja ocupado!')
    else:
        print('Insira um valor valido')

def Xganhou(): # verificar se X vence na rodada
    if matriz[0][0] == 'x' and matriz[0][1] == 'x' and matriz [0][2] == 'x':
        print(' X ganhou')
        exit()
    elif matriz[0][2] == 'x' and matriz[1][1] == 'x' and matriz [2][0] == 'x':
        print(' X ganhou')
        exit()
    elif matriz [1][0] == 'x' and matriz [1][1] == 'x' and matriz [1][2] == 'x':
        print('X ganhou')
        exit()
    elif matriz [0][0] == 'x' and matriz [1][1] == 'x' and matriz [2][2] == 'x':
        print('X ganhou')
        exit()
    elif matriz [0][0] == 'x' and matriz [1][0] == 'x' and matriz [2][0] == 'x':
        print('X ganhou')
        exit()
    elif matriz [0][1] == 'x' and matriz [1][1] == 'x' and matriz [2][1] == 'x':
        print('X ganhou')
        exit()
    elif matriz [0][2] == 'x' and matriz [1][2] == 'x' and matriz [2][2] == 'x':
        print('X ganhou')
        exit()

def CSganhou(): # verificar se o CIRCULO vence na rodada
    if matriz[0][0] == 'o' and matriz[0][1] == 'o' and matriz [0][2] == 'o':
        print(' Circulo ganhou')
        exit()
    elif matriz[0][2] == 'o' and matriz[1][1] == 'o' and matriz [2][0] == 'o':
        print(' Circulo ganhou')
        exit()
    elif matriz [1][0] == 'o' and matriz [1][1] == 'o' and matriz [1][2] == 'o':
        print('Circulo ganhou')
        exit()
    elif matriz [0][0] == 'o' and matriz [1][1] == 'o' and matriz [2][2] == 'o':
        print('Circulo ganhou')
        exit()
    elif matriz [0][0] == 'o' and matriz [1][0] == 'o' and matriz [2][0] == 'o':
        print('Circulo ganhou')
        exit()
    elif matriz [0][1] == 'o' and matriz [1][1] == 'o' and matriz [2][1] == 'o':
        print('Circulo ganhou')
        exit()
    elif matriz [0][2] == 'o' and matriz [1][2] == 'o' and matriz [2][2] == 'o':
        print('Circulo ganhou')
        exit()
    
for l in range (3):
    for c in range(3):
        print(f'{matriz[l][c]:^5}|', end='')
    print()
    print('-----+-----+-----|')

while True : #repete ate que alguem ganhe ou de empate
    print('vai jogar [X] onde?')
    xis = int(input(''))
    limparTela()
    xs(xis)
    Xganhou() # verifica se X ganha nesta rodada
    print('Vai jogar [O] onde?')
    circulo = int(input(''))
    limparTela()
    cs(circulo)
    CSganhou() # verifica se O circulo ganha nesta rodada
    