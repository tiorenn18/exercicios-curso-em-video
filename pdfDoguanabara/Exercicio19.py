''' 19) Crie um algoritmo que leia o nome e as duas notas de um aluno, calcule a sua
média e mostre na tela. No final, analise a média e mostre se o aluno teve ou
não um bom aproveitamento (se ficou acima da média 7.0). '''

print('--------- MEDIAS ---------')
nome = str(input('Nome do aluno: '))
nota1 = float(input('Primeira nota: '))
nota2 = float(input('Segunda nota: '))
media = (nota1 + nota2) / 2

print()
if media >= 7.0:
    print(f'O aluno {nome} teve media de: {media} pontos, e teve um bom aproveitamento.')
else:
    print(f'O aluno {nome} teve media de: {media} Pontos, e ficou abaixo da media minima desejada')