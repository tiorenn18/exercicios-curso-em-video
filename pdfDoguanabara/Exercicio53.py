'''53) Faça um programa que leia a idade e o sexo de 5 pessoas, mostrando no final:
a) Quantos homens foram cadastrados
b) Quantas mulheres foram cadastradas
c) A média de idade do grupo
d) A média de idade dos homens
e) Quantas mulheres tem mais de 20 anos'''

i = 0
idade = 0
sexo = ''
mulheres = 0
homens = 0
mediaH = 0
mulheres20 = 0
somagrupo = 0
somaH = 0
mediagp = 0

while i < 5:
    idade = int(input(f'Qual a idade da {i + 1} pessoa: '))
    sexo = str(input('Qual sexo desta pessoa? [femino/masculino]: '))
    somagrupo += idade
    if sexo == 'masculino':
        homens += 1
        somaH += idade
    if sexo == 'feminino':
        mulheres += 1
        if idade > 20:
            mulheres20 += 1
    i += 1

mediagp = somagrupo / 5
mediaH = somaH / homens

print()
print('---- Homens')
print(f'idade media {mediaH} anos, homens cadastrados: {homens}')
print()
print('---- Mulheres')
print(f'Foram cadastradas {mulheres20} Mulheres acima de 20 anos, Mulheres cadastradas: {mulheres} ')
print()
print(f'Idade Media do grupo: {mediagp} anos ')