''' 60) Desenvolva um algoritmo que leia o nome, a idade e o sexo de várias pessoas.
O programa vai perguntar se o usuário quer ou não continuar. No final, mostre:
a) O nome da pessoa mais velha
b) O nome da mulher mais jovem
c) A média de idade do grupo
d) Quantos homens tem mais de 30 anos
e) Quantas mulheres tem menos de 18 anos '''

nomeMaisVeia = ''
NomeMulherMaisJovem = ''
resp = ''
homens30 = 0
mulheres17 = 0
sexo = ''
i = 0
nome = ''
idadeveia = 0
idadejovem = 0
soma = 0

while True:
    while resp != 'n':
        nome = str(input(f'Qual o nome da pessoa [{i + 1}]: '))
        idade = int(input(f'Qual a idade de {nome}? '))
        sexo = str(input(f'Qual sexo de {nome}? [m/h]: '))
        i += 1
        soma += idade

        if idade > idadeveia:
            idadeveia = idade
            nomeMaisVeia = nome

        if sexo == 'm':
            if idadejovem == 0:
                idadejovem = idade
                NomeMulherMaisJovem = nome

                if idade < idadejovem:
                    NomeMulherMaisJovem = nome
                if idade < 18:
                    mulheres17 += 1
            
        if sexo == 'h' and idade > 30:
            homens30 += 1
        resp = str(input('Quer continuar? [s/n]: '))
    if resp == 'n':
        break

media = soma / i

print()
print(f'O nome da pessoa mais velha é {nomeMaisVeia}')
print()
print(f'O nome da mulher mais jovem é {NomeMulherMaisJovem}')
print()
print(f'A idade media do grupo é de: {media:.0f} anos.')
print()
print(f'tem {homens30} Homens acima dos 30 anos ')
print()
print(f'Tem {mulheres17} Mulheres com menos de 18 anos. ')