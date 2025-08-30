x = 4
y = 8

def soma (a,b):
    x += 1
    y += 2
    somar = a + b
    return somar 

result = soma(x, y)
print(f'Valor de X = {x}')
print(f'Valor de Y = {y}')
print(f'a soma entre {x} e {y} é igual a: {result}')