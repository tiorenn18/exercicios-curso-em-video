''' 13) Faça um algoritmo que leia o salário de um funcionário, calcule e mostre o seu novo salário, com 15% de aumento. '''

nome = str(input('O nome do funcionario: ')) # Recbe o nome do funcionario
salario = float(input('Salario atual do funcionario: R$ ')) # recebe a informaçao do salario atual do funcionario
aumento = salario * 0.15 # calcula o valor da porcentagem encima do salario do usuario
Novo_salario = salario + aumento # adiciona o valor do aumento ao salario

print() # Espaçamento entre as linhas
print(f'O novo salario do funcionario {nome} é de: R$ {Novo_salario:.2f}') # mostra o salario novo do funcionario com o aumento atribuido 