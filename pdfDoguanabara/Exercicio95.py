''' 95) Refaça o exercício 90, só que agora em forma de função Somador(), que vai
receber dois parâmetros e vai retornar o resultado da soma entre eles para o
programa principal '''

def somador (a,b):
    soma = a + b
    return soma

num1 = int(input('Digite o primeiro valor: '))
num2 = int(input('Digite o segundo Valor: '))
soma = somador(num1,num2)

print(f'A função de {num1} + {num2} = {soma}')