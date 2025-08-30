''' 46) Crie um programa que calcule e mostre na tela o resultado da soma entre 6 +
8 + 10 + 12 + 14 + ... + 98 + 100. '''

i = 6
somafinal = 0

while i < 100:
    print(f'{i} + {i+2}')
    soma = i + (i+2)
    i += 2
    somafinal += soma
print(f'O resultado é: {somafinal}')