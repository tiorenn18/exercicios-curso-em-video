''' 75) Crie um programa que preencha automaticamente (usando lógica, não apenas
atribuindo diretamente) um vetor numérico com 15 posições com os primeiros
elementos da sequência de Fibonacci:
1 1 2 3 5 8 13 21 34 55 89 144 233 377 610 987 '''

vetor = []
num1 = 0
num2 = 1
proxNum = 0

vetor.append(num1)
vetor.append(num2)

for i in range (15):
    proxNum = num1 + num2
    num1 = num2
    num2 = proxNum
    vetor.append(proxNum)

print(f'{vetor}')