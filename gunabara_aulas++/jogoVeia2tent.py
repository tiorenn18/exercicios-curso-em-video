m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] # MATRIZ PARA O JOGO DA VELHA
jogada = 9 # NUMEROS DE JOGADAS

import os # importei o (os) para limpar o terminal  
def limparTela():
    os.system('cls' if os.name == 'nt' else 'clear') # funçao para armazenar o comando para chamalo quando quiser

def mostrar_matriz(): # uma funçao para mostrar a matriz (para diminuir o tamanho do codigo)
    for l in range (3): # numeros de linhas
        for c in range (3): # numeros de colunas
            print(f'{m[l][c]:^5}|', end='') # mostra centralizado
        print() # quebra a linha
        print('-----+-----+-----|')

def xs(a): # funcao que verifica a jogada de [x] e atualiza a matriz se for valida
    if a > 0 and a < 10:
        match a:
            case 1: # verifica se é possivel e se sim retorna a matriz
                if m [0][0] != 'o': 
                    m [0][0] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 2:
                if m [0][1] != 'o':
                    m [0][1] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 3:
                if m [0][2] != 'o':
                    m [0][2] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 4:
                if m [1][0] != 'o':
                    m [1][0] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 5:
                if m [1][1] != 'o':
                    m [1][1] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 6:
                if m [1][2] != 'o':
                    m [1][2] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 7:
                if m [2][0] != 'o':
                    m [2][0] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 8:
                if m [2][1] != 'o':
                    m [2][1] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 9:
                if m [2][2] != 'o':
                    m [2][2] = 'x'
                else:
                    print('insira um valor que nao esteja ocupado.')
    else:
        print('insira um valor existente')

def Os(a): # verifica se a jogada do [o] e se for valida atualiza a matriz
    if a > 0 and a < 10:
        match a:
            case 1: # verifica se é possivel e se sim retorna a matriz
                if m [0][0] != 'x':
                    m [0][0] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 2:
                if m [0][1] != 'x':
                    m [0][1] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 3:
                if m [0][2] != 'x':
                    m [0][2] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 4:
                if m [1][0] != 'x':
                    m [1][0] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 5:
                if m [1][1] != 'x':
                    m [1][1] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 6:
                if m [1][2] != 'x':
                    m [1][2] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 7:
                if m [2][0] != 'x':
                    m [2][0] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 8:
                if m [2][1] != 'x':
                    m [2][1] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')
            case 9:
                if m [2][2] != 'x':
                    m [2][2] = 'o'
                else:
                    print('insira um valor que nao esteja ocupado.')     
    else:
        print('insira um valor existente')

def Xganhou(): # verificar se X vence na rodada
    if m[0][0] == 'x' and m[0][1] == 'x' and m [0][2] == 'x': # verifica as linhas horizontal (1)
        print()
        exit('X é o grande vencedor')
    elif m[0][2] == 'x' and m[1][1] == 'x' and m [2][0] == 'x': # verifica a diagonal direita
        print()
        exit('X é o grande vencedor')
    elif m [1][0] == 'x' and m [1][1] == 'x' and m [1][2] == 'x': # verifica a linha horizontal (2)
        print()
        exit('X é o grande vencedor')
    elif m [0][0] == 'x' and m [1][1] == 'x' and m [2][2] == 'x': # verifica a diagonal esquerda
        print()
        exit('X é o grande vencedor')
    elif m [0][0] == 'x' and m [1][0] == 'x' and m [2][0] == 'x': # verifica a linha vertical (1)
        print()
        exit('X é o grande vencedor')
    elif m [0][1] == 'x' and m [1][1] == 'x' and m [2][1] == 'x': # verifica a linha vertical (2)
        print()
        exit('X é o grande vencedor')
    elif m [0][2] == 'x' and m [1][2] == 'x' and m [2][2] == 'x': # verifica a linha vertical (3)
        print()
        exit('X é o grande vencedor')
    elif m [2][0] == 'x' and m [2][1] == 'x' and m [2][2] == 'x': # verifica a linha horizontal (3)
        print()
        exit('X é o grande vencedor')

def Oganhou(): # verificar se o CIRCULO vence na rodada
    if m[0][0] == 'o' and m[0][1] == 'o' and m [0][2] == 'o': # verifica as linhas horizontal (1)
        print()
        exit('CIRCULO é o Grande vencedor')
    elif m[0][2] == 'o' and m[1][1] == 'o' and m [2][0] == 'o': # verifica a diagonal direita
        print()
        exit('CIRCULO é o Grande vencedor')
    elif m [1][0] == 'o' and m [1][1] == 'o' and m [1][2] == 'o': # verifica a linha horizontal (2)
        print()
        exit('CIRCULO é o Grande vencedor')
    elif m [0][0] == 'o' and m [1][1] == 'o' and m [2][2] == 'o': # verifica a diagonal esquerda
        print()
        exit('CIRCULO é o Grande vencedor')
    elif m [0][0] == 'o' and m [1][0] == 'o' and m [2][0] == 'o': # verifica a linha vertical (1)
        print()
        exit('CIRCULO é o Grande vencedor')
    elif m [0][1] == 'o' and m [1][1] == 'o' and m [2][1] == 'o': # verifica a linha vertical (2)
        print()
        exit('CIRCULO é o Grande vencedor')
    elif m [0][2] == 'o' and m [1][2] == 'o' and m [2][2] == 'o': # verifica a linha vertical (3)
        print()
        exit('CIRCULO é o Grande vencedor')
    elif m [2][0] == 'o' and m [2][1] == 'o' and m [2][2] == 'o': # verifica a linha horizontal (3)
        print()
        exit('CIRCULO é o Grande vencedor')

while jogada > 0: # enquanto a variavel (jogada) que inicialmente recebe 9 for maior que 0 loopa as informaçoes

    limparTela() # limpa o terminal
    mostrar_matriz() # mostra a raiz com os elementos atualizados

    x = int(input(' vai jogar [x] em qual posição ? ')) # obtem a informaçao de onde vai ser jogado X
    xs (x) # verifica se é possivel a jogada e se sim retorna a matriz

    limparTela() # limpa o terminal
    mostrar_matriz() 
    Xganhou() # verifica se X ganhou

    jogada -=1 # diminiu 1 no contador de jogadas

    if jogada == 0: # se (jogada) chegar a 0 quebra o loop
        break 

    o = int(input(' vai Jogar [O] em qual posição ? ')) # obtem a informaçao de onde vai ser jogado O
    Os(o) #verifica se é possivel a jogada e se sim retorna a matriz#

    limparTela()
    mostrar_matriz()
    Oganhou()

    jogada -= 1 # diminiu mais um em (jogada)

print() 
exit('---!DEU VELHA!---') # se todos os espaços forem selecionados e ninguem foi dado como vencedor termina o loop e é considerado velha