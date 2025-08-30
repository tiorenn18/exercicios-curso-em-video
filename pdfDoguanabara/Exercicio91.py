''' 91) Desenvolva um algoritmo que leia dois valores pelo teclado e passe esses
valores para um procedimento Maior() que vai verificar qual deles é o maior e
mostrá-lo na tela. Caso os dois valores sejam iguais, mostrar uma mensagem
informando essa característica. '''

def maior(a,b):
    if a > b:
        print(f'O valor {a} é maior que o Valor {b}')
    elif b > a:
        print(f'O valor {b} é maior que o Valor {a}')
    else:
        print(f'O valor {a} e {b} são iguais e não tem um maior entre eles.')

num1 = int(input('Digite o primeiro valor: '))
num2 = int(input('Digite o segundo valor: '))

maior(num1,num2)