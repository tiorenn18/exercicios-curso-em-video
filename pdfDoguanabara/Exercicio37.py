''' 37) Uma empresa precisa reajustar o salário dos seus funcionários, dando um
aumento de acordo com alguns fatores. Faça um programa que leia o salário atual,
o gênero do funcionário e há quantos anos esse funcionário trabalha na empresa.
No final, mostre o seu novo salário, baseado na tabela a seguir:
- Mulheres
 - menos de 15 anos de empresa: +5%
 - de 15 até 20 anos de empresa: +12%
 - mais de 20 anos de empresa: +23%
- Homens
 - menos de 20 anos de empresa: +3%
 - de 20 até 30 anos de empresa: +13%
 - mais de 30 anos de empresa: +25 '''

print('------ REAJUSTE SALARIAL ')
print()

salario = float(input('Salario atual do funcionario: '))
tempoDEempresa = int(input('O funcionario trabalha na empresa a quantos anos? '))
genero = str(input('Genero do funcionario [feminino/masculino]: '))

print()
print('------ NOVO SALÁRIO ')
print()

if genero == 'feminino' and tempoDEempresa < 15:
    salarioFinal = salario + (salario * 0.05)
    print(f'O salario final da funcionaria é de: {salarioFinal}')
elif genero == 'feminino' and tempoDEempresa >= 15 and tempoDEempresa <= 20 :
    salarioFinal = salario + (salario * 0.12)
    print(f'O salario final da funcionaria é de: {salarioFinal}')
elif genero == 'feminino' and tempoDEempresa >= 15 and tempoDEempresa <= 20 :
    salarioFinal = salario + (salario * 0.12)
    print(f'O salario final da funcionaria é de: {salarioFinal}')
elif genero == 'feminino' and tempoDEempresa > 20 :
    salarioFinal = salario + (salario * 0.23)
    print(f'O salario final da funcionaria é de: {salarioFinal}')
if genero == 'masculino' and tempoDEempresa < 20:
    salarioFinal = salario + (salario * 0.03)
    print(f'O salario final do funcionario é de: {salarioFinal}')
elif genero == 'masculino' and tempoDEempresa >= 20 and tempoDEempresa <= 30:
    salarioFinal = salario + (salario * 0.13)
    print(f'O salario final do funcionario é de: {salarioFinal}')
elif genero == 'masculino' and tempoDEempresa > 30:
    salarioFinal = salario + (salario * 0.25)
    print(f'O salario final do funcionario é de: {salarioFinal}')
