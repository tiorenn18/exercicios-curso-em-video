nota1 = float(input('Primeira nota: '))
nota2 = float(input('Segunda nota: '))
media = (nota1 + nota2) / 2

if media >= 7:
    print('-------------------------')
    print(f'Nota: {media:.2f} pontos')
    print('Você foi aprovado')
else:
    if media >= 5 and media < 7:
        print('--------------------------')
        print(f'Nota : {media:.2f} pontos')
        print('Você está em recuperação.')
        print('--------------------------')
    else:
        print('-------------------------')
        print(f'Nota: {media:.2f} pontos')
        print('Você foi reprovado')
        print('-------------------------')
        exit()

