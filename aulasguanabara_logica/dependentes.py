nome = input('Informe seu nome: ')
salario = int(input('Iinforme seu salario R$: '))
dependentes = int(input('Informe quantos dependentes você tem: '))
nvsalario = 0

match dependentes:
    case 0:
        nvsalario = salario * 1.05 
    case 1 | 2 | 3:
      nvsalario = salario * 1.10
    case 4 | 5 | 6:
        nvsalario = salario * 1.15
    case _:
        nvsalario = salario * 1.18

print(f'O o novo salario de {nome} é de: R$ {nvsalario:.2f}')
