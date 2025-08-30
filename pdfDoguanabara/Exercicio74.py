''' 74) Crie um programa que preencha automaticamente (usando lógica, não apenas
atribuindo diretamente) um vetor numérico com 10 posições, conforme abaixo:
5 3 5 3 5 3 5 3 5 3 '''

vetor = []

for i in range (5,10):
    i = 5
    vet = i - 2
    vetor.append(i )
    vetor.append(vet)
    
print(f'{vetor}')