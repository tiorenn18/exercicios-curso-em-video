numero_contador = int(input('até onde quer contar? ' ))
num = 0
contador = 0
soma = 0
maior = 0
menor = 0

while contador < numero_contador:
    print('digite um valor: ')
    num = int(input(''))
    soma = soma + num

    if contador == 0:
        menor = num
    if num > maior:
        maior = num
        contador = contador + 1
    elif num < menor:
        menor = num
        contador = contador + 1
    else:
        contador = contador + 1

print(f'a soma de todos os valores é igual a: {soma}. ')
print(f'o maior numero foi: {maior}')
print(f'o menor numero foi: {menor}')