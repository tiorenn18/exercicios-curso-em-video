''' 30) [DESAFIO] Refaça o algoritmo 25, acrescentando o recurso de mostrar que tipo
de triângulo será formado:
 - EQUILÁTERO: todos os lados iguais
 - ISÓSCELES: dois lados iguais
 - ESCALENO: todos os lados diferentes '''

reta1 = float(input('Digite o tamanho da primeira reta: '))
reta2 = float(input('Digite o tamanho da segunda reta: '))
reta3 = float(input('Digite o tamanho da terceira reta: '))

print()

if reta1 < (reta2 + reta3) and reta2 < (reta1 + reta3) and reta3 < (reta2 + reta1):
    print('é possivel formar um triangulo com estas 3 retas.')
    
else:
    print('não é possivel formar um triangulo com estas 3 retas.')
    exit()

print()

if reta1 == reta2 and reta2 == reta3:
    print('o Triangulo que pode ser formado pode ser um triangulo equilatero.')
elif reta1 == reta2 and reta2 != reta3 or reta2 == reta3 and reta3 != reta1 or reta3 == reta1 and reta1 != reta2: 
    print('o Triangulo que pode ser formado pode ser um triangulo isósceles.')
elif reta1 != reta2 and reta2 != reta3 or reta2 != reta3 and reta3 != reta1 or reta3 != reta1 and reta1 != reta2:
    print('o Triangulo que pode ser formado pode ser um triangulo escaleno')