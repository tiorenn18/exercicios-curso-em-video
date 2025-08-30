''' 25) [DESAFIO] Crie um programa que leia o tamanho de três segmentos de reta.
Analise seus comprimentos e diga se é possível formar um triângulo com essas
retas. Matematicamente, para três segmentos formarem um triângulo, o comprimento
de cada lado deve ser menor que a soma dos outros dois. '''

reta1 = float(input('Digite o tamanho da primeira reta: '))
reta2 = float(input('Digite o tamanho da segunda reta: '))
reta3 = float(input('Digite o tamanho da terceira reta: '))

print()

if reta1 < (reta2 + reta3) and reta2 < (reta1 + reta3) and reta3 < (reta2 + reta1):
    print('é possivel formar um triangulo com estas 3 retas.')
else:
    print('não é possivel formar um triangulo com estas 3 retas.')