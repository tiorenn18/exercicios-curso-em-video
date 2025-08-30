''' 57) Desenvolva um aplicativo que leia o salário e o sexo de vários funcionários.
No final, mostre o total de salários pagos aos homens e o total pago às
mulheres. O programa vai perguntar ao usuário se ele quer continuar ou não
sempre que ler os dados de um funcionário. '''

salario = 0
salarioh = 0
salariom = 0
somaSal = 0
sexo = ''
continuar = ''


while True:
    while continuar != 'nao':
        salario = float(input('Quanto o funcionario recebe: '))
        sexo = str(input('Qual sexo do funcionario [h/m]: '))
        somaSal += salario

        if sexo == 'h':
            salarioh += salario
        if sexo == 'm':
            salariom += salario

        print()
        continuar = str(input('Você quer continuar [sim/nao]: '))
    if continuar != 'sim':
        break
print(f'O total de valor gasto em salarios foi de: R$ {somaSal:.2f}')
print(f'Sendo que foi dado o valor total de salario para os homens de: R$ {salarioh:.2f} ')
print(f'Sendo que foi dado o valor total de salario para as mulheres de: R$ {salariom:.2f} ')

