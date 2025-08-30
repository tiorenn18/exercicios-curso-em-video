''' 12) Crie um programa que leia o preço de um produto, calcule e mostre o seu PREÇO PROMOCIONAL, com 5% de desconto. '''
 
valor_inicial = float(input('digite o valor do produto ')) #  recebe o valor inicial do produto
desconto = valor_inicial * 0.05 # retorna o desconto
valor_final = valor_inicial - desconto # subtrai o dessconto do valor incial e nos retorna o valor final

print() # espacamento de linhas
print(f'com a promoçao de hoje de 5% de desconto seu produto ira sair pelo valor de: R$ {valor_final:.2f}') # mostra o valor final do produto ja com o desonto atribuido