''' 97) Refaça o exercício 91, só que agora em forma de função Maior(), mas faça uma
adaptação que vai receber TRÊS números como parâmetro e vai retornar qual foi o
maior entre eles. '''

def maior(a,b,c):
    if a > b and c:
        print(f'O valor {a} é maior que o Valor {b} e {c}')
        return a
    elif b > a and c:
        print(f'O valor {b} é maior que o Valor {a} e {c}')
        return b
    elif c > a and b:
        print(f'O valor {c} é maior que o Valor {a} e {b}')
        return c
    if a == b and a > c:
        print(f'O valor {a} e {b} são iguais e maiores que o Valor {c}')
        return a
    elif b == a and b > c:
        print(f'O valor {b} e {a} são iguais e maiores que o Valor {c}')
        return b
    elif c == a and c > b:
        print(f'O valor {c} e {a} são iguais e maiores que o Valor {b}')
        return c
    else:
        print(f'O valores são iguais e não tem um maior entre eles.')
        return ''

num1 = int(input('Digite o primeiro valor: '))
num2 = int(input('Digite o segundo valor: '))
num3 = int(input('Digite o Terceiro valor: '))

maiornum = maior(num1,num2,num3)

if num1 != num2 and num2 != num3:
    print(f'O maior numero é {maiornum}')
elif num1 == num2 and num1 > num3:
    print(f'O maior numero é {maiornum}')
elif num2 == num3 and num2 > num1:
    print(f'O maior numero é {maiornum}')
elif num3 == num2 and num3 > num1:
    print(f'O maior numero é {maiornum}')
else:
    print(f'O maior numero é {maiornum}')
