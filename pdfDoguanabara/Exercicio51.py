''' 51) Faça um aplicativo que leia o preço de 8 produtos. No final, mostre na tela
qual foi o maior e qual foi o menor preço digitados. '''

prod = 0
menorVal = 0
maiorVal = 0
i = 0

while i < 3:
    prod = float(input(f'Qual valor do {i+1} produto? '))
    if menorVal == 0:
        menorVal = prod
    print()
    if prod > maiorVal:
        maiorVal = prod
    elif menorVal > prod:
        menorVal = prod
    i += 1

print()
print(f' o valor mais alto foi de: R$ {maiorVal:.2f} e o valor mais baixo foi de: R$ {menorVal:.2f}')