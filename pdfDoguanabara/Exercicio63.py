''' 63) Crie um programa usando a estrutura “faça enquanto” que leia vários números.
A cada laço, pergunte se o usuário quer continuar ou não. No final, mostre na
tela:
a) O somatório entre todos os valores
b) Qual foi o menor valor digitado
c) A média entre todos os valores
d) Quantos valores são pares '''

soma = 0
pares = 0
maiorValor = 0
MenorValor = 0
i = 0
resp = ''

while True:
    while resp != 'n':
        num = int(input(f'Digite o valor [{i + 1}]: '))

        if MenorValor ==  0:
            MenorValor = num

        i += 1
        soma += num
        if num > maiorValor:
            maiorValor = num
        if num < MenorValor:
            MenorValor = num
        if num % 2 == 0:
            pares += 1
        print()

        resp = str(input('Você quer continuar [s/n]: '))
    if resp == 'n':
        break

media = soma / i

print()
print(f'A soma de todos valores é de: {soma}')
print()
print(f'O maior valor foi: {maiorValor}')
print()
print(f'O menor valor foi: {MenorValor}')
print()
print(f'Ao todo foram registrados {pares} numeros pares.')
print()
print(f'A media dos valores é de: {media:.0f}')