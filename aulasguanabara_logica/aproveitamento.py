n1 = float(input('Primeira nota: '))
n2 = float(input('segundo nota: '))
media = (n1 + n2) / 2
aproveitamento = ''

match media:
    case _ if media >= 9 and media >= 10:
        aproveitamento = 'A'
    case _ if media >= 7 and media <= 8:
        aproveitamento = 'B'
    case _ if media >= 5 and media <= 6:
        aproveitamento = 'C'
    case _ if media >= 3 and media <= 4:
        aproveitamento = 'D'
    case _ if media >= 2 and media <=3 :
        aproveitamento = 'E'
    case _:
        aproveitamento = 'F'

print(f'A média do aluno é: {media:.2f} pontos')
print(f'O aproveitamento do aluno: {aproveitamento} ')