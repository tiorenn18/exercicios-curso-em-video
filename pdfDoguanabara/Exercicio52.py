'''52) Crie um algoritmo que leia a idade de 10 pessoas, mostrando no final:
a) Qual é a média de idade do grupo
b) Quantas pessoas tem mais de 18 anos
c) Quantas pessoas tem menos de 5 anos
d) Qual foi a maior idade lida'''

i = 0
maior18 = 0
menor5 = 0
maiorIdade = 0
soma = 0

while i < 5:
    idade = int(input(f'Idade da {i + 1} pessoa: '))
    soma += idade 
    if idade > 18:
        maior18 += 1
    if idade < 5:
        menor5 += 1
    i += 1
    if idade > maiorIdade:
        maiorIdade = idade

print()

media = soma / 5

print(f'A media da idade do grupo é {media} anos tem {maior18} pessoas com mais de 18 anos e {menor5} pessoas menores de 5 anos.')
print()
print(f'A maior idade do grupo é de: {maiorIdade}')
