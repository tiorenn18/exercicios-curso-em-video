''' 84) Crie um programa que leia o nome e a idade de 9 pessoas e guarde esses
valores em dois vetores, em posições relacionadas. No final, mostre uma listagem
contendo apenas os dados das pessoas menores de idade. '''

nomes = []
idades = [] 

for i in range (3):
    nome = str(input(f'Nome da {i + 1} pessoa: '))
    idade = int(input(f'Idade da {i + 1} pessoa: '))

    # if idade < 18:
        #nomeMenor.append[nome]
        #idadesMenor.append[idade]

    nomes.append(nome)
    idades.append(idade)

for i in range (len(idades)):
    if idades[i] < 18:
        print(f'[{nomes[i]} tem {idades[i]} anos] ', end='')

#print(f'{nomeMenor}')
#print(f'{idadesMenor}')