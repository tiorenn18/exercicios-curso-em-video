''' 100) Melhore o exercício 96, criando além da função Media() uma outra função
chamada Situacao(), que vai retornar para o programa principal se o aluno está
APROVADO, em RECUPERAÇÃO ou REPROVADO. Essa nova função, vai receber como
parâmetro o resultado retornado pela função Media(). '''

def Media (a,b):
    media = (a + b) / 2
    return media

def situacao (a):
    if a > 6:
        print('O aluno está aprovado')
    elif a > 3 and a <= 6:
        print('O aluno está em recuperação')
    else:
        print('O aluno está reprovado')

num1 = float(input('Digite a primeira nota do aluno: '))
num2 = float(input('Digite a segunda nota do aluno: '))

print()
print('----- MÉDIA')

mediaAluno = Media(num1,num2)

print(f'A media do aluno é de: {mediaAluno}')
print()

print('------ SITUAÇÃO')
situacao(mediaAluno)