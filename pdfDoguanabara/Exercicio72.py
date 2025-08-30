''' 72) Crie um programa que preencha automaticamente (usando lógica, não apenas
atribuindo diretamente) um vetor numérico com 10 posições, conforme abaixo:
5 10 15 20 25 30 35 40 45 50 '''

vetor = []
i = 1


for i in range (1, 10 + 1):
    i = i * 5
    vetor.append(i)

print(f'{vetor}')