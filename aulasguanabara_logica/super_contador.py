contador = 0
resposta = 0

while True :
    print('----------MENU---------')
    print(' [1] Contar de 1 a 10')
    print(' [2] Contar de 10 a 1')
    print(' [3] Sair')
    print('-----------------------')

    resposta = int(input('Digite um numero: '))
    print('-----------------------')

    if resposta <= 0 and resposta > 3 :
        print('Por favor coloque apenas numeros que estao na lista.') 

    if resposta == 1:
        while contador  < 10 :
            print(f' {contador + 1}')
            contador += 1

        print('---------------------')    
        print(' Terminei de contar ')

    if resposta == 2:
        contador = 10
        
        while contador >= 1:
            print(f'{contador}')
            contador -= 1

        print('---------------------')    
        print(' Terminei de contar ')

    else:
        print('Você saiu do programa.')

        break