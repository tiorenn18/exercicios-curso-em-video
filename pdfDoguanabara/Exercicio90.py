''' 90) Desenvolva um algoritmo que leia dois valores pelo teclado e passe esses
valores para um procedimento Somador() que vai calcular e mostrar a soma entre eles. '''

def somador(a,b):
    soma = a + b
    return soma

print('----- Somando')
print()
num1 = int(input('Digite o primeiro valor: '))
num2 = int(input('Digite o segundo valor: '))

resultado = somador(num1,num2)

print()
print('------ Resultado')
print(f' {num1} + {num2} = {resultado}')