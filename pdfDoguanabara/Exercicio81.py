''' 81) Crie um programa que leia a idade de 8 pessoas e guarde-as em um vetor. No
final, mostre: 
a) Qual é a média de idade das pessoas cadastradas
b) Em quais posições temos pessoas com mais de 25 anos
c) Qual foi a maior idade digitada (podem haver repetições)
d) Em que posições digitamos a maior idade '''

idades = []
somaid = 0
maioridade = 0
posicaoMaioriDade = []
posicoes25 = []
pessoasmaior = 0

for i in range (8):
    idade = int(input(f'Digite a idade da {i + 1} pessoa: '))
    if idade > 25:
        posicoes25.append(i)
    somaid += idade
    if idade >= maioridade:
        maioridade = idade
        posicaoMaioriDade.append(i)
        pessoasmaior += 1
    idades.append(idade)

mediaidade = somaid / 8

print()
print(f'A idade media do grupo é de: {mediaidade:.0f} Anos')
print(f'Posição das pessoas com +25 anos: {posicoes25}')
print(f'Maior idade registrada: {maioridade}')
print(f'Posição da maior idade {posicaoMaioriDade}')
print(f'{pessoasmaior} Pessoas com a maior idade ')

