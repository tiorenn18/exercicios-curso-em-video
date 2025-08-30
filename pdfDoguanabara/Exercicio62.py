''' 62) Faça um programa usando a estrutura “faça enquanto” que leia a idade de
várias pessoas. A cada laço, você deverá perguntar para o usuário se ele quer ou
não continuar a digitar dados. No final, quando o usuário decidir parar, mostre
na tela:
a) Quantas idades foram digitadas
b) Qual é a média entre as idades digitadas
c) Quantas pessoas tem 21 anos ou mais. '''

resp = ''
idades = 0
idade = 0
i = 0 
soma = 0
idade20 = 0

while True:
    while resp != 'n':
        idade = int(input(f'Qual a idade do [{i+1}]: '))
        idades += 1
        if idade >= 21:
            idade20 += 1
        i += 1
        soma += idade
        
        resp = str(input('Quer continuar? [s/n]: '))
    if resp == 'n':
        break
print()

media = soma / idades

print(f'Ao todo foram digitadas {idades} idades.')
print(f'A idade media é de: {media:.0f} anos ')
print(f'Ao todo Tem {idade20} pessoas com 21 anos ou mais. ')