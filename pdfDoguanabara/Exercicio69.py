''' 69) [DESAFIO] Desenvolva um programa que leia o primeiro termo e a razão de uma
PA (Progressão Aritmética), mostrando na tela os 10 primeiros elementos da PA e
a soma entre todos os valores da sequência. '''


''' aₙ = a₁ + (n-1) * r '''

a1 = int(input('Insira o primeiro termo: '))
r = int(input('Qual a razao desta progresão? '))
termos = int(input('Até qual termo você quer ir: '))
a10 = 0
soma = 0

for an in range (1,10 + 1):
    a10 = a1 + (an - 1) * r
    print(f'{a10:^5}', end='')
    soma += a10

print()
print(f'\n A soma de todos os termos é igual a: {soma}')