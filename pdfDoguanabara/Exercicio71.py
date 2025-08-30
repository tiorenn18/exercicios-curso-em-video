''' 71) Faça um programa que preencha automaticamente um vetor numérico com 8
posições, conforme abaixo:
999 999 999 999 999 999 999 999 '''

vetor = []

for i in range (8):
    num = int(input(f'Digite o {i +1 } valor: '))
    vetor.append(num)

print(f'{vetor}')