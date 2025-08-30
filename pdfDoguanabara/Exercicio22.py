''' 22) Escreva um programa que leia o ano de nascimento de um rapaz e mostre a sua
situação em relação ao alistamento militar.
 - Se estiver antes dos 18 anos, mostre em quantos anos faltam para o
alistamento.
 - Se já tiver depois dos 18 anos, mostre quantos anos já se passaram do
alistamento. '''

ano_nasc = int(input('Em que ano você nasceu? '))
idade = 2025 - ano_nasc
tempoUltrapassado = 0

print()
if idade == 18:
    print(f'você tem {idade} Anos e já pode se alistar.')
elif idade < 18:
    print(f'Você tem {idade} Anos e ainda nao pode se alistar.   obs: idade de alistamento (18 anos)  ')
else:
    tempoUltrapassado = idade - 18
    print(f'Você tem {idade} Anos e já se passaram {tempoUltrapassado} anos da data do seu alistamento. ')