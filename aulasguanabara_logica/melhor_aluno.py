quantidade_alunos = int(input('digite a quantidade de alunos: '))
nome = ''
nota = 0
melhor_aluno = ''
melhor_nota = 0
contador = 0

if quantidade_alunos <= 0:
    print('a quantidade de alunos precisa ser maior que 0')
    exit()

while contador < quantidade_alunos:
    print(f' digite o nome do aluno {contador+1}')
    nome = input('')

    print(f' digite a nota do aluno {contador+1}')
    nota = float(input(''))

    if nota > melhor_nota:
        melhor_nota = nota
        melhor_aluno = nome

    contador += 1

print(f' o melhor aluno foi: {melhor_aluno} com a nota: {melhor_nota:.2f} pontos.')
