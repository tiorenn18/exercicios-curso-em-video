''' 89) Crie um programa que melhore o procedimento Gerador() da questão anterior
para que o programador possa escolher uma entre três bordas:
 +-------=======------+ Borda 1
 ~~~~~~~~:::::::~~~~~~~ Borda 2
 <<<<<<<<------->>>>>   Borda 3  
'''

def gerador (a,b,c):
    match c:
        case 1:
            print('+-----====-----+')
            for i in range (b):
                print( f'{a}')
            print('+-----====-----+')
        case 2:
            print('~~~~~~::::~~~~~~')
            for i in range (b):
                print( f'{a}')
            print('~~~~~~::::~~~~~~')
        case 3:
            print('<<<<---------->>>>')
            for i in range (b):
                print( f'{a}')
            print('<<<<-------->>>>')

mensgam = str(input('Qual mensagem você gostaria de mostrar? '))
numeros = int(input('Quantas vezes quer repetir a mensagem? '))

print('Qual Borda gostaria de usar? ')
print()
print('+-----======-----+ | Borda 1')
print('~~~~~~::::::~~~~~~ | Borda 2' )
print('<<<<---------->>>> | borda 3')
print()

borda = int(input('Borda: '))

print()

if borda > 0 and borda <= 3:
    gerador(mensgam,numeros,borda)