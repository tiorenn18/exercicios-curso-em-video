''' 8) Desenvolva um programa que leia uma distância em metros e mostre os valores relativos em outras medidas. '''

distancia = float(input(' insira a distancia em metros: ')) # Recebe o valor em metros para ser convertido para as respectivas medidas 
distanciaKm = distancia / 10 / 10 / 10
distanciaHm = distancia / 10 / 10
distanciaDam = distancia / 10               # Converte os valores para as respectivas medidas 
distanciaDm = distancia * 10
distanciaCm = distancia * 10 * 10
distanciaMM = distancia * 10 * 10 * 10

print(f'a distancia de {distancia:.2f} metros equivale a: ')  # Mostra a distancia inserida anteriormente e da seguimento para as conversoes
print()  # espaçamento de linhas 
print(f'{distanciaKm} Km') 
print(f'{distanciaHm} Hm')
print(f'{distanciaDam} Dam')        # Mostra as respectivas conversoes
print(f'{distanciaDm} Dm')
print(f'{distanciaCm} Cm')
print(f'{distanciaMM} Mm')