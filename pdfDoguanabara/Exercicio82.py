''' 82) Faça um algoritmo que leia a nota de 10 alunos de uma turma e guarde-as em
um vetor. No final, mostre:
a) Qual é a média da turma
b) Quantos alunos estão acima da média da turma
c) Qual foi a maior nota digitada
d) Em que posições a maior nota aparece '''

alunosacima = 0
notas = []
maiorNota = 0
PosicaoMaior = []
soma = 0

for i in range (10):
    nota = float(input(f'Qual a nota do {i + 1}. aluno: '))
    soma += nota
    if nota > maiorNota:
        maiorNota = nota
    notas.append(nota)

media = soma / 10

for i in range (len(notas)):
    if notas[i] > media:
        alunosacima += 1
    if notas[i] == maiorNota:
        PosicaoMaior.append([i])
    

print(f'As notas dos alunos: {notas}')
print(f'Maior Nota {maiorNota:.2f} nas posiçoes {PosicaoMaior}')
print(f'Media da turma: {media:.2f} pontos')
print(f'Alunos acima da media: {alunosacima}')