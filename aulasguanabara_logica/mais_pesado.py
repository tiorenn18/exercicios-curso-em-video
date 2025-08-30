import os

nome = ''
peso = 0
nome_do_mais_pesado = ''
mais_pesado = 0
i = 0

def limpar_tela():
    if os.name == 'nt' :
        os.system('cls')
    else: os.system ('clear')

def topo ():
    limpar_tela()
    print('-----------------------------------------------')
    print('  O   M A I S    P E S A D O  ')
    print(f'maior peso ate agora: {mais_pesado} kg ')
    print('-----------------------------------------------')

for i in range (0,5):
    topo()
    nome = str(input('Digite o nome: '))
    peso = float(input(f'quanto {nome} pesa? '))

    if peso > mais_pesado:
        mais_pesado = peso
        nome_do_mais_pesado = nome
    
topo()
print(f'A pessoa mais pesada foi {nome_do_mais_pesado} com {mais_pesado} quilos.')
