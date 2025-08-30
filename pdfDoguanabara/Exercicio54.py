''' 54) Desenvolva um aplicativo que leia o peso e a altura de 7 pessoas, mostrando
no final:
a) Qual foi a média de altura do grupo
b) Quantas pessoas pesam mais de 90Kg
c) Quantas pessoas que pesam menos de 50Kg tem menos de 1.60m
d) Quantas pessoas que medem mais de 1.90m pesam mais de 100Kg. '''

i = 0
alturaMedia = 0
pessoas90 = 0
pessoasBaixas = 0
pessoasAltas = 0
somaal = 0

while i < 7:
    peso = float(input(f'Quanto pesa em (kgs) a {i + 1} pessoa: '))
    altura = float(input(f'Qual a altura em (metros): '))
    somaal += altura
    if peso > 90:
        pessoas90 += 1
    if peso < 50 and altura < 1.60:
        pessoasBaixas =+ 1
    if peso > 100 and altura > 1.90:
        pessoasAltas += 1
    i += 1

alturaMedia = somaal / 7

print()
print(f'A media de altura foi de: {alturaMedia}')
print(f'Tem {pessoas90} pessoas com mais de 90kgs. ')
print(f'Tem {pessoasBaixas} pessoas com menos de 50kgs e altura menor que 1.60')
print(f'Tem {pessoasAltas} pessoas com mais de 100kgs e altura mair que 1.90')
