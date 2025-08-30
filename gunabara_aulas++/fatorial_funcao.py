num = int(input('digite um numero: '))
def fatoracao (a):
    contador = a -1
    fatorial = a
    while contador > 0:
        fatorial = fatorial * contador
        contador -= 1
    return fatorial

fatorial = fatoracao (num)
print(f' o numero {num} tem sua fatoraçao total de: {fatorial}')