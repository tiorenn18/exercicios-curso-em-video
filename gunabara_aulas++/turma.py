import os

def limparTela():
  if os.name == 'nt': 
    os.system('cls')
  else: 
    os.system('clear')

nome = []
n1 = []
n2 = []
media = []
i = 0
sm = 0
mt = 0
total_acima_da_media = 0

for i in range (0,4):
    print(f'aluno {i + 1}')

    elemento_nome = str(input('nome: '))
    elemento_nota1 = float(input('primeira nota: '))
    elemento_nota2 = float(input('segunda nota: '))
    elemento_media = (elemento_nota1 + elemento_nota2) / 2

    sm = sm + elemento_media

    nome.append(elemento_nome)
    n1.append(elemento_nota1)
    n2.append(elemento_nota2)
    media.append(elemento_media)

mt = sm/4
limparTela()
for i in range (len(nome)):
   print(f'{nome[i]:10} {media[i]:.2f}')
   if media[i] > mt:
    total_acima_da_media += 1

print(f'a media da turma é: {mt:.1f}')
print('')
print(f'Ao todo temos {total_acima_da_media} alunos acima da media')