''' 92) Crie uma lógica que leia um número inteiro e passe para um procedimento
ParOuImpar() que vai verificar e mostrar na tela se o valor passado como
parâmetro é PAR ou ÍMPAR. '''

def parImpar (a):
    if a % 2 == 0:
        print(f'O valor {a} é Par.')
    else:
        print(f'O valor {a} é Impar.')

print()
print('---------- Impar ou Par')

num = int(input('Digite um Valor: '))

print()
parImpar(num)
