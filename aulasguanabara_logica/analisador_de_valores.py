num = 0
soma = 0
media = 0
div_5 = 0
nulos = 0
soma_pares = 0
i = 0
qtd = 6

for i in range (1,qtd):
    num = int(input(f'Digite o {i}° Valor: '))
    soma += num
    media = soma / (qtd - 1)

    if num % 5 == 0:
        div_5 += 1

    if num == 0:
        nulos += 1
        
    if num % 2 == 0:
        soma_pares += num

print(f'A soma entre os valores é: {soma}')
print(f'A media entre os valores é: {media}')
print(f'Valores divisiveis por cinco: {div_5}')
print(f'Valores nulos: {nulos}')
print(f'A soma dos valores pares é: {soma_pares}')