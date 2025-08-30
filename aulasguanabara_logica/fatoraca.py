num = 0
contador = num - 1
fatorial = num
resposta = ''

while True:
    
    num = int(input(' digite um numero: '))
    contador = num - 1
    fatorial = num

    while contador > 0:
            print(f' {contador} x {num}')
            fatorial = fatorial * contador

            contador -= 1

    print(f' o total do fatorial de {num} é = {fatorial}')

    resposta = input(' quer continuar? sim/nao: ')
    if resposta != 'sim':
        break