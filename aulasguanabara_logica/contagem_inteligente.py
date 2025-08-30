inicio = int(input('insira o numero do inicio: '))
fim = int(input('insira o numero do fim: '))
contador = 0

if inicio == fim:
    print(' escreva um numero com pelo menos 1 numero de diferença do fim ')
    exit()

if inicio > fim:
    contador = inicio 
    while contador >= fim:
        print(f'a contagem está em: {contador}')
        contador -= 1
else:
    contador = inicio
    while contador <= fim:
        print(f'a contagem está em: {contador}')
        contador += 1