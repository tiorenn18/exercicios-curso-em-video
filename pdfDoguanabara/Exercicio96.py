''' 96) Crie um programa que tenha uma função Media(), que vai receber as 2 notas de
um aluno e retornar a sua média para o programa principal. '''

def Media (a,b):
    media = (a + b) / 2
    return media

num1 = float(input('Digite a primeira nota do aluno: '))
num2 = float(input('Digite a segunda nota do aluno: '))
mediaAluno = Media(num1,num2)

print(f'A media do aluno é de: {mediaAluno}')