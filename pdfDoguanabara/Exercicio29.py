''' 29) Desenvolva um programa que leia o nome de um funcionário, seu salário,
quantos anos ele trabalha na empresa e mostre seu novo salário, reajustado de
acordo com a tabela a seguir:
 - Até 3 anos de empresa: aumento de 3%
 - entre 3 e 10 anos: aumento de 12.5%
 - 10 anos ou mais: aumento de 20% '''

print('-----AUMENTO-SALARIAL-----')

nome = str(input('Nome do funcionario: '))
salario = float(input('Salario do funcionario: '))
TempoDeTrabalho = int(input('Quantos anos de trabalho na empresa o funcionario tem: '))
salarioFinal = 0

print()

if TempoDeTrabalho > 0 and TempoDeTrabalho <= 3:
    aumento = salario * 0.03
    salarioFinal = salario + aumento
    print(f'O funcionario {nome} tem {TempoDeTrabalho} anos de trabalho e seu salario foi reajustado para: R$ {salarioFinal}')
elif TempoDeTrabalho > 3 and TempoDeTrabalho < 10:
    aumento = salario * 0.125
    salarioFinal = salario + aumento
    print(f'O funcionario {nome} tem {TempoDeTrabalho} anos de trabalho e seu salario foi reajustado para: R$ {salarioFinal}')
elif TempoDeTrabalho >= 10:
    aumento = salario * 0.20
    salarioFinal = salario + aumento
    print(f'O funcionario {nome} tem {TempoDeTrabalho} anos de trabalho e seu salario foi reajustado para: R$ {salarioFinal}')
else:
    print(f'O funcionario {nome} tem menos de 1 ano de empresa e nao está disponivel seu aumento salario por anos de empresa.')