''' 14) A locadora de carros precisa da sua ajuda para cobrar seus serviços. Escreva
um programa que pergunte a quantidade de Km percorridos por um carro alugado e a
quantidade de dias pelos quais ele foi alugado. Calcule o preço total a pagar,
sabendo que o carro custa R$90 por dia e R$0,20 por Km rodado.'''

dias_alugados = int(input(' Por quantos dias o veiculo foi alugado: '))
kMs = float(input('Quantos kms foram percoridos com o veiculo? '))
valor_final = (dias_alugados * 90) + (kMs * 0.20)

print()
print(f'O valor total contando os dias e kms rodados é de: R$ {valor_final:.2f}')