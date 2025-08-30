''' 78) Escreva um programa que leia 15 números e guarde-os em um vetor. No final,
mostre o vetor inteiro na tela e em seguida mostre em que posições foram
digitados valores que são múltiplos de 10. '''

vetor = []
posicao = []

for i in range (5):
    num = int(input(f'Digite o {i + 1 } valor: '))
    if num % 10 == 0:
        posicao.append(i)

    vetor.append(num)

print(f'{vetor}')
print(f'os numeros multiplos por 10 estao na posição: {posicao}')