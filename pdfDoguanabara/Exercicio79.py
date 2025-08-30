''' 79) Desenvolva um programa que leia 10 números inteiros e guarde-os em um vetor.
No final, mostre quais são os números pares que foram digitados e em que
posições eles estão armazenados. '''

numeros = []
pares = []
posicaoPar = []

for i in range (10):
    num = int(input(f'Digite o {i + 1} Valor: '))
    if num % 2 == 0:
        pares.append(num)
        posicaoPar.append(i)
    numeros.append(num)

print()
print(f'Os numeros digitados foram {numeros}')
print(f'Numeros pares = {pares}')
print(f'Os numeros pares estao localizados nas posições: {posicaoPar}')