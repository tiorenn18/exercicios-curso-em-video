''' 6) Faça um programa que leia um número inteiro e mostre o seu antecessor e seu sucessor. '''

num = int(input('Digite um valor: ')) # Recebe o valor 
numAnt = num - 1 # subtrai um numero para pegar seu antecessor
numSuc = num + 1 # adiciona um numero para pegar seu sucessor

print() # Espaçamento de linhas 
print(f'O numero [{num}] tem seu antecessor como {numAnt} e seu sucessor como {numSuc}') # Mostra o numero inserido junto ao seu antecessor e sucessor