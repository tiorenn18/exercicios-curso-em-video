''' 85) Faça um algoritmo que leia o nome, o sexo e o salário de 5 funcionários e
guarde esses dados em três vetores. No final, mostre uma listagem contendo
apenas os dados das funcionárias mulheres que ganham mais de R$5 mil. '''

nomes = []
sexos = []
salarios = []
muieFD = []


for i in range (2):
    nome = str(input('Nome do funcionario: '))
    sexo = str(input('sexo do funcionario [homem/mulher]: '))
    salario = int(input('Salario do funcionario: '))
    
    if sexo == 'm' and salario > 5000:
        muieFD.append(nome)
        muieFD.append(sexo)
        muieFD.append(salario)

    nomes.append(nome)
    sexos.append(sexo)
    salarios.append(salario)
    
print('------- DADOS GERAIS')

for i in range (len(nomes)):
    print(f'Nome do funcionario: {nomes[i]} Sexo: {sexos[i]} e Salario de: R$ {salarios[i]}')

print()
print('----- MULHERES COM MAIS DE 5K SALARIO')
print(f'{muieFD}')