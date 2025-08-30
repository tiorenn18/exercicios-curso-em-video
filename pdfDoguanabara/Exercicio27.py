''' 27) Crie um programa que leia duas notas de um aluno e calcule a sua média,
mostrando uma mensagem no final, de acordo com a média atingida:
 - Média até 4.9: REPROVADO
 - Média entre 5.0 e 6.9: RECUPERAÇÃO
 - Média 7.0 ou superior: APROVADO '''

print('------APROVADO OU REPROVADO------')
print()

nome = str(input('Nome do aluno: '))
n1 = float(input('Primeira nota: '))
n2 = float(input('Segunda nota: '))
media = (n1 + n2) / 2

print()

if media >= 0 and media < 4.9:
    print(f'O aluno {nome} teve media de: {media} pontos e está reprovado.')
elif media > 4.9 and media <= 6.9:
    print(f'O aluno {nome} teve media de: {media} pontos e está em recuperação.')
elif media >= 7.0:
    print(f'O aluno {nome} teve media de: {media} pontos e está Aprovado.')
else:
    print('está media não existe.')