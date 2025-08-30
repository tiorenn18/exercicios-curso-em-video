''' 68) Crie um programa que leia sexo e peso de 8 pessoas, usando a estrutura
“para”. No final, mostre na tela:
a) Quantas mulheres foram cadastradas
b) Quantos homens pesam mais de 100Kg
c) A média de peso entre as mulheres
d) O maior peso entre os homens '''

peso = 0
sexo = ''
mulheres = 0
homens100kg = 0
pesoMuie = 0
maiorPesoH = 0
somaPeso = 0
i = 0

for i in range (8):
    sexo = str(input(f'Qual sexo da pessoa {i + 1} [f/m]: '))
    peso = float(input('Quanto esta pessoa pesa: '))
    if sexo == 'f':
        mulheres += 1
        somaPeso += peso
    if sexo == 'm':
        if maiorPesoH < peso:
            maiorPesoH = peso
        if peso > 100:
            homens100kg += 1

pesoMuie = somaPeso / mulheres

print()
print(f'Ao todo foram cadastradas {mulheres} mulheres. ')
print()
print(f'O total de Homens com mais de 100kgs é de: {homens100kg} ')
print()
print(f'A media de peso das mulheres é de: {pesoMuie:.2f} kgs')
print()
print(f'O homem mais pesado pesa: {maiorPesoH:.2f} kgs. ')