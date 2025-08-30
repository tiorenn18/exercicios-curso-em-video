''' 24) Faça um algoritmo que pergunte a distância que um passageiro deseja
percorrer em Km. Calcule o preço da passagem, cobrando R$0.50 por Km para
viagens até 200Km e R$0.45 para viagens mais longas. '''

distancia = float(input('Qual a distancia em quilometros ate seu destino? '))

print()
if distancia < 0:
    print('Insira uma Distancia que seja pelo menos de 1km')

if distancia > 0 and distancia <= 200:
    valorPasagem = distancia * 0.50
    print(f'Você ira percorrer {distancia:.1f} Kms e sua passagem ficará no valor de: R$ {valorPasagem:.2f}')
else:
    valorPasagem = distancia * 0.45
    print(f'Você ira percorrer {distancia:.1f} Kms e sua passagem ficará no valor de: R$ {valorPasagem:.2f}')