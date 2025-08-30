contador = 0
total = 0
total_impar = 0

for contador in range (0,6):
    num = int(input('digite um valor: '))

    if num >= 0 and num <= 10:
        total += 1
    
    if num % 2 == 1:
            total_impar = total_impar + num

print(f'ao todo foram {total} valores entre 0 e 10')
print(f'nesse intervalo a soma de impares é de: {total_impar}')