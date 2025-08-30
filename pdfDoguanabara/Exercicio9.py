''' 9) Faça um algoritmo que leia quanto dinheiro uma pessoa tem na carteira (em R$) e mostre quantos dólares ela pode comprar. '''
''' Considere US$1,00 = R$3,45. '''

valorEmRs = float(input('Digite o valor de dinheiro tens R$: ')) # Recebe o valor que o usuario tem em reais e será convertido para dolar
dolares = valorEmRs / 5.41 # converte o valor em reais para dolares

print() # espaçamento de linhas
print(f' Com {valorEmRs} Você pode comprar US$ {dolares:.2f} dolares ') # Mostra a quantia de dolares que pode ser obtida.