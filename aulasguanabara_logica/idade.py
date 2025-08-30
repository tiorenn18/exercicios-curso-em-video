ano = int(input('em que ano nós estamos? '))
nasc = int(input('em que ano voce nasceu? '))
idade = int(ano - nasc)

if ano <= nasc:
    print('insira uma data de nascimento que seja pelo menos um ano menor que a data atual. ')
    exit()
elif idade >= 18:
    print(f'voce ja é maior de idade e tem {idade} anos')
else:
    print(f' voce tem {idade} anos')