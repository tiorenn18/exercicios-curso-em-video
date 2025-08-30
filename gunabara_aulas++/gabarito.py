gabarito = []
nome = []
nota = []
notaprov = 0
media = 0
i = 0
j = 0

for i in range (5):
    gabarito_notas = str(input(f'Questao {i + 1} = '))
    gabarito.append(gabarito_notas)

while j < 3:
    print(f'aluno {j + 1}')

    nome_aluno = input('nome do aluno: ')
    nome.append(nome_aluno)
    for i in range (len(gabarito)):
        gabarito_alunosnota = str(input(f'Questao {i + 1}: '))
        if gabarito_alunosnota == gabarito[i]:

            notaprov += 2
    
    nota.append(notaprov)
    media += notaprov

    if notaprov > 0:
        notaprov = 0
    j += 1

media = media / 3
for i in range (len(nome)):
    print(f'{nome[i]:5} {nota[i]}')
print(f'a media da turma é: {media:.1f}')
