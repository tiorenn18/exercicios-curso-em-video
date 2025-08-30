''' 10) Faça um algoritmo que leia a largura e altura de uma parede, calcule e
mostre a área a ser pintada e a quantidade de tinta necessária para o serviço,
sabendo que cada litro de tinta pinta uma área de 2metros quadrados. '''

comprimento = float(input('Qual o comprimento da Parede? ')) # recebe informaçao sobre o comprimento da parede
altura = float(input('Qual a altura da Parede? ')) # recebe informaçao sobre a altura da parede
AreadaParede = comprimento * altura  # calcula a area da parede
tinta = AreadaParede / 2 # calcula quantos litros sao necesarios 

print() # espacamento entre linhas 
print(f'para {AreadaParede}² seriam necesarios {tinta} litros') # mostra a area da parede e a quantidade de litros de tinta necessarios para pintar tal