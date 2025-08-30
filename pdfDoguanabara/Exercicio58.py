''' 58) Faça um algoritmo que leia a idade de vários alunos de uma turma. O programa
vai parar quando for digitada a idade 999. No final, mostre quantos alunos
existem na turma e qual é a média de idade do grupo. '''

idade = 0
alunos = 0 
somaid = 0

while True:
    while idade != 999:
        idade = int(input('Qual a idade do aluno: '))
        print()

        alunos += 1
        somaid += idade

    if idade == 999:
        somaid -= 999
        break

media = somaid / alunos

print()
print(f'Foram ao todo {alunos} alunos e a media de idade é de: {media}')