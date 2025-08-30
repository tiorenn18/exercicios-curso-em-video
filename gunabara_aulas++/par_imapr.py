n1 = int(input('digite um numero: '))

def imparEpar (a):
    if a % 2 == 0:
        return 'PAR'
    else:
        return 'IMPAR'
resultado = imparEpar(n1)
print(f' O numero {n1} é {resultado}')