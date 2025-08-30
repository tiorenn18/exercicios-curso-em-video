''' 15) Crie um programa que leia o número de dias trabalhados em um mês e mostre o
salário de um funcionário, sabendo que ele trabalha 8 horas por dia e ganha R$25
por hora trabalhada. '''

diasTrabalhados = int(input('Total de Dias trabalhados esse mês: '))
salario = (8 * 25) * diasTrabalhados

print()
print(f'O salario do funcionario tendo trabalhado {diasTrabalhados} Dias é de: R$ {salario:.2f} ')