''' 23) Numa promoção exclusiva para o Dia da Mulher, uma loja quer dar descontos
para todos, mas especialmente para mulheres. Faça um programa que leia nome,
sexo e o valor das compras do cliente e calcule o preço com desconto. Sabendo
que:
 - Homens ganham 5% de desconto
 - Mulheres ganham 13% de desconto '''

nome = str(input('Qual seu nome? '))
sexo = str(input('Qual seu Sexo [femino/masculino]: '))
valorProd = float(input('Qual o valor do produto que você comprou? '))
valorFinal = 0

print()
if sexo == 'masculino':
    descontoH = valorProd * 0.05
    valorFinal = valorProd - descontoH
    print(f'Olá senhor {nome}, Seu produto de: R$ {valorProd:.2f} sairá pelo valor de: R$ {valorFinal:.2f}')
else:
    descontoM = valorProd * 0.15
    valorFinal = valorProd - descontoM
    print(f'Olá senhorita {nome}, Seu produto de: R$ {valorProd:.2f} sairá pelo valor de: R$ {valorFinal:.2f}')