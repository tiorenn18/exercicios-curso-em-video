''' 11) Desenvolva uma lógica que leia os valores de A, B e C de uma equação do segundo grau e mostre o valor de Delta. '''

# como ler uma equaçao de segunjdo grau: [ ax² + bx + c = 0 ] a = x² e b = x obs: [ c nao apresenta x ] 

a = int(input('Digite o valor de A: '))
b = int(input('Digite o valor de B: '))     # recebe os valores dos respectivos coeficientes
c = int(input('Digite o valor de C: '))
valdelta = (b ** 2) - 4 * ( a  * c) # utilizando a seguinte expresão ele obtem o valor de delta e o retorna 

print() # Espaçamento das linhas 
print(f'O valor de delta é: {valdelta} ')