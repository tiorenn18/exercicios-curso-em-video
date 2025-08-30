import random

matriz = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]


for l in range (4):
    for c in range (4):
        matriz[l][c] = random.randint(1,10)
        
def mostrarMatriz ():
    for l in range (4):
        for c in range (4):
            print(f'{matriz[l][c]:^5}', end='')
        print()
    print()

def mostrarDiagonal ():
    for l in range (4):
        for c in range (4):
            if l == c:
                print(f'{matriz[l][c]:^5}', end='')
            else:
                print(" " * 4, end="") 
        print()
    print()

def mostrarTringuloSup ():
    for l in range (4):
        for c in range (4):
            if l < c :
                print(f'{matriz[l][c]:^5}', end='')
            else:
                print(" " * 5, end="") 
        print()

def MostrarTriangulosInf():
    for l in range (4):
        for c in range (4):
            if l > c :
                print(f'{matriz[l][c]:^5}', end='') 
        print()
    print()

while True:

    print('  Menu de opcões  ')
    print('-------------------------------')
    print('[1] Mostrar matriz ')
    print('[2] Mostrar coluna principal ')
    print('[3] Mostrar triangulo superior ')
    print('[4] Mostrar triangulo inferior ')
    print('[5] Sair')

    resp = int(input('opcão: '))

    print('')

    match resp:
        case 1:
            mostrarMatriz()
        case 2:
            mostrarDiagonal()
        case 3:
            mostrarTringuloSup()
        case 4:
            MostrarTriangulosInf()
        case 5:
            exit('[Saindo...]')