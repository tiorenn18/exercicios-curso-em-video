''' 99) Faça um programa que possua uma função chamada Potencia(), que vai receber
dois parâmetros numéricos (base e expoente) e vai calcular o resultado da
exponenciação.
Ex: Potencia(5,2) vai calcular 52 = 25  '''

def potencia (a,b):
    potenciaçao = a ** b
    return potenciaçao

print('------- POTENCIAÇÃO ')
print()

num1 = int(input('Digite o valor: '))
num2 = int(input('Digite o expoente : '))
resultado = potencia(num1,num2)

print()
print(f'{num1} elevado a {num2} é igual a: {resultado}')