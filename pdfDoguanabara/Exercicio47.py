''' 47) Desenvolva um aplicativo que mostre na tela o resultado da expressão 500 +
450 + 400 + 350 + 300 + ... + 50 + 0 '''

print('----- Contando e somando ')
print()

i = 500
somafi = 0
 
while i > 0:
    print(f'{i} + {i-50}')
    soma = i + (i - 50)
    somafi += soma
    i -= 50
    
print(f'o resultado é {somafi}')