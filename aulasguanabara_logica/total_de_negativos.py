num = 0 
contador = 0
num_contador = int(input(' insira um numero ate onde contar: '))
total_negativos = 0

if num_contador <= 0:
    print(' escreva um valor que seja maior que zero')
    exit()

while contador < num_contador:
    print(f' numero {contador + 1} ')
    num = int(input('digite um valor: '))

    if num < 0 :
        total_negativos += 1

    contador += 1

print(f' o total de numeros negativos foi: {total_negativos} ')