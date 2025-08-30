import random

matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
aleatorio = [1,2,3,4,5,6,7,8,9]
total_pares = 0

for linha in range (3):
    for coluna in range (3):
        numeros_aleatorios = random.randint(0, 10)
        matriz[linha][coluna] = numeros_aleatorios

print('\n A matriz 3x3 foi preenchida')

for linha in range (3):
    for coluna in range (3):
        
        if matriz[linha][coluna] % 2 == 0:

            print(f' [{matriz[linha][coluna]}]',end='')
            total_pares += 1 
        else:
            print(f'  {matriz[linha][coluna]} ',end='')

    print()
print()
print(f'o total de numeros pares na matriz foi de: {total_pares}')

