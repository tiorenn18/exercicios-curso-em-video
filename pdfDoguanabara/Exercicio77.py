'''  77) Faça um programa que leia 7 nomes de pessoas e guarde-os em um vetor. No
final, mostre uma listagem com todos os nomes informados, na ordem inversa
daquela em que eles foram informados. '''

vetor = []

for i in range (7):
    nome = str(input(f'informe o {i + 1} nome: '))
    vetor.append(nome)

print(f'{vetor[::-1]}')